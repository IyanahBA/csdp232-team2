"""Run using python test_manager.py (temporary data; no real orders changed)."""
import os
import tempfile
import unittest
from pathlib import Path

TEMP=tempfile.TemporaryDirectory()
os.environ['FLOWER_DATA_DIR']=TEMP.name
os.environ['TEAM_DATA_FILE']=str(Path(TEMP.name)/'entries.json')
from app import app, models
from werkzeug.security import generate_password_hash

class ManagerTests(unittest.TestCase):
    def setUp(self):
        app.config['TESTING']=True
        self.client=app.test_client()
        models.set_setting('manager_password',generate_password_hash('test-password-only'))
    def token(self,path):
        self.client.get(path)
        with self.client.session_transaction() as s: return s['csrf']
    def post(self,path,token,**values):
        return self.client.post(path,data=dict(csrf_token=token,**values))
    def test_workflow(self):
        self.assertEqual(self.client.get('/entries').status_code,302)
        self.assertEqual(self.client.get('/staff').status_code,302)
        self.assertEqual(self.client.post('/staff/flowers',data={}).status_code,400)
        token=self.token('/staff/login')
        self.assertEqual(self.post('/staff/flowers',token,name='Unauthorized').status_code,302)
        self.assertEqual(self.post('/staff/login',token,username='manager',password='wrong').status_code,401)
        self.assertEqual(self.post('/staff/login',token,username='manager',password='test-password-only').status_code,302)
        token=self.token('/staff')
        data=dict(name='Test Lotus',species='Nelumbo',description='Example',price='12.50')
        self.assertEqual(self.post('/staff/flowers',token,**data).status_code,302)
        item=next(x for x in models.flowers() if x['name']=='Test Lotus')
        self.post('/staff/flowers',token,**data)
        self.assertEqual(sum(x['name']=='Test Lotus' for x in models.flowers()),1)
        self.post('/staff/flowers',token,name='Bad',species='Bad',description='Bad',price='-1')
        self.assertFalse(any(x['name']=='Bad' for x in models.flowers()))
        self.assertIn(b'Test Lotus',self.client.get('/catalog.html').data)
        self.assertIn(b'Test Lotus',self.client.get(f'/detail.html?id={item["id"]}').data)
        self.assertIn(b'Test Lotus',self.client.get('/order.html').data)
        self.assertEqual(self.post('/submit',token,name='Buyer',email='bad',flower=item['id'],quantity=2).status_code,400)
        self.assertEqual(self.post('/submit',token,name='Buyer',email='buyer@example.com',flower=item['id'],quantity=2,total='0').status_code,200)
        self.assertEqual(models.get_entries()[-1]['total'],'$25.00')
        self.assertIn(b'Buyer',self.client.get('/entries').data)
        self.post(f'/staff/flowers/{item["id"]}/visibility',token,active='0')
        self.assertNotIn(b'Test Lotus',self.client.get('/catalog.html').data)
        self.assertEqual(self.client.get(f'/detail.html?id={item["id"]}').status_code,404)
        self.post('/staff/logout',token)
        self.assertEqual(self.client.get('/entries').status_code,302)

if __name__=='__main__': unittest.main(verbosity=2)
