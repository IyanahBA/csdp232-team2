"""Independent learning prototype based on the original Flower Business Co. app.
AI-assisted: ChatGPT. Manager mode is outside original Activity 5 TODO scope.
Do not submit as coursework unless instructor permits this expanded assistance.
"""
from datetime import timedelta
from decimal import Decimal, InvalidOperation
from functools import wraps
from getpass import getpass
import hmac
import os
import re
import secrets
import sqlite3
import sys
import uuid

from flask import Flask, abort, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
import models

models.init()
app=Flask(__name__)
app.config.update(SECRET_KEY=os.environ.get('FLOWER_SECRET_KEY') or models.setting('secret_key'), SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax', SESSION_COOKIE_SECURE=os.environ.get('FLOWER_HTTPS')=='1', PERMANENT_SESSION_LIFETIME=timedelta(hours=2), MAX_CONTENT_LENGTH=32*1024)

@app.template_filter('money')
def money(cents):
    return f'${cents // 100:,}.{cents % 100:02d}'

@app.context_processor
def common():
    if 'csrf' not in session: session['csrf']=secrets.token_urlsafe(32)
    return {'csrf_token':session['csrf'], 'manager_logged_in': bool(session.get('manager'))}

@app.before_request
def csrf_protection():
    if request.method=='POST':
        token=session.get('csrf','')
        if not token or not hmac.compare_digest(token,request.form.get('csrf_token','')): abort(400, 'Invalid form token. Reload the page and try again.')

@app.after_request
def headers(response):
    response.headers['X-Content-Type-Options']='nosniff'
    response.headers['X-Frame-Options']='DENY'
    response.headers['Referrer-Policy']='same-origin'
    if request.path.startswith('/staff') or request.path in ('/entries','/entries.html','/submit'):
        response.headers['Cache-Control']='no-store'
    return response

def staff_only(fn):
    @wraps(fn)
    def wrapped(*args,**kwargs):
        if not session.get('manager'): return redirect(url_for('staff_login'))
        return fn(*args,**kwargs)
    return wrapped

@app.get('/health')
def health(): return {'status':'ok'}

@app.get('/')
@app.get('/index.html')
@app.get('/home.html')
def home(): return render_template('home.html', flowers=models.flowers()[:2])

@app.get('/catalog.html')
def catalog(): return render_template('catalog.html',flowers=models.flowers())

@app.get('/about.html')
def about(): return render_template('about.html')

@app.get('/detail.html')
def detail():
    id=request.args.get('id',type=int)
    if id is None: return redirect(url_for('catalog'))
    item=models.flower(id)
    if not item: abort(404)
    return render_template('detail.html',flower=item)

@app.get('/order.html')
def order(): return render_template('order.html', flowers=models.flowers(), selected=request.args.get('id',type=int), values={})

# AI-assisted: ChatGPT (independent prototype)
@app.post('/submit')
def submit():
    values=request.form.to_dict()
    name=values.get('name','').strip(); email=values.get('email','').strip(); id=request.form.get('flower',type=int); quantity=request.form.get('quantity',type=int)
    item=models.flower(id) if id is not None else None
    if not 1<=len(name)<=120 or len(email)>254 or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email) or not item or quantity is None or not 1<=quantity<=100:
        return render_template('order.html',flowers=models.flowers(),selected=id,values=values,error='Enter a name, valid email, available flower and quantity from 1 to 100.'),400
    entry={'order_id':uuid.uuid4().hex[:12].upper(),'name':name,'email':email,'flower':item['name'],'flower_id':id,'quantity':quantity,'unit_price':money(item['price_cents']),'total':money(item['price_cents']*quantity)}
    models.save_entry(entry)
    return render_template('thanks.html',entry=entry)

@app.route('/staff/login',methods=['GET','POST'])
def staff_login():
    if session.get('manager'): return redirect(url_for('staff'))
    configured=bool(models.setting('manager_password'))
    if request.method=='POST':
        username=request.form.get('username',''); password=request.form.get('password','')
        saved=models.setting('manager_password')
        if saved and username=='manager' and len(password)<=256 and check_password_hash(saved,password):
            session.clear(); session['manager']=True; session.permanent=True
            return redirect(url_for('staff'))
        return render_template('login.html',configured=configured,error='Invalid staff credentials.'),401
    return render_template('login.html',configured=configured)

@app.post('/staff/logout')
@staff_only
def staff_logout():
    session.clear()
    return redirect(url_for('home'))

@app.get('/staff')
@staff_only
def staff(): return render_template('staff.html',flowers=models.flowers(False),order_count=len(models.get_entries()))

@app.post('/staff/flowers')
@staff_only
def staff_add():
    name=request.form.get('name','').strip(); species=request.form.get('species','').strip(); description=request.form.get('description','').strip(); price=request.form.get('price','').strip()
    if not (1<=len(name)<=100 and 1<=len(species)<=120 and 1<=len(description)<=1200 and re.fullmatch(r'\d{1,5}(?:\.\d{1,2})?',price)):
        flash('Enter a name, species, description and a valid price (up to two decimals).','error'); return redirect(url_for('staff'))
    try:
        cents=int(Decimal(price)*100)
        if cents<=0: raise ValueError()
        models.add_flower(name,species,description,cents)
    except sqlite3.IntegrityError:
        flash('A flower with that name already exists.','error'); return redirect(url_for('staff'))
    except (InvalidOperation,ValueError):
        flash('Price must be greater than zero.','error'); return redirect(url_for('staff'))
    flash(f'{name} added to the public catalog.','success')
    return redirect(url_for('staff'))

@app.post('/staff/flowers/<int:id>/visibility')
@staff_only
def staff_visibility(id):
    value=request.form.get('active')
    if value not in ('0','1'): abort(400)
    if not models.set_active(id,value=='1'): abort(404)
    flash('Catalog visibility updated.','success')
    return redirect(url_for('staff'))

# AI-assisted: ChatGPT (independent prototype)
@app.get('/entries')
@app.get('/entries.html')
@app.get('/staff/orders')
@staff_only
def entries(): return render_template('entries.html',entries=list(reversed(models.get_entries())))

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='init-manager':
        password=getpass('Create manager password (at least 12 characters): ')
        confirm=getpass('Confirm password: ')
        if password!=confirm or not 12<=len(password)<=256: sys.exit('Passwords must match and contain 12 to 256 characters.')
        models.set_setting('manager_password',generate_password_hash(password))
        models.set_setting('secret_key',secrets.token_hex(32))
        print('Manager configured. Username: manager. Start or restart the app to log in.')
    elif len(sys.argv)==1:
        app.run(host='127.0.0.1',port=5000,debug=False)
    else: sys.exit('Usage: python app.py [init-manager]')
