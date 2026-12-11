// Cart lives in the browser (localStorage). Prices are always re-checked by the server at checkout.
const KEY = "fbc_cart";
const get = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } };
const save = c => { try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {} badge(); };
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function badge() { const n = get().reduce((s, i) => s + i.qty, 0); document.querySelectorAll(".badge").forEach(b => b.textContent = n); }

document.addEventListener("click", e => {
  const b = e.target.closest("[data-add]"); if (!b) return;
  const q = document.getElementById("qty"), qty = q ? Math.max(1, parseInt(q.value) || 1) : 1;
  const c = get(), i = c.find(x => x.id === b.dataset.add);
  i ? i.qty += qty : c.push({ id: b.dataset.add, qty });
  save(c); b.textContent = "Added ✓"; setTimeout(() => b.textContent = "Add to cart", 1200);
});

const box = document.getElementById("cart-box");
if (box) fetch("/api/products").then(r => r.json()).then(d => {
  const by = Object.fromEntries(d.products.map(p => [p.id, p]));
  function draw() {
    const c = get().filter(i => by[i.id]); save(c);
    document.getElementById("checkout").hidden = !c.length;
    if (!c.length) { box.innerHTML = '<p>Your cart is empty. <a href="/catalog.html">Browse the shop</a></p>'; return; }
    let sub = 0;
    box.innerHTML = c.map(i => { const p = by[i.id]; sub += p.price * i.qty;
      return `<div class="row"><img class="thumb" src="${esc(p.image || '/img/placeholder.svg')}" alt=""><b>${esc(p.name)}</b>
      <input type="number" min="1" max="${p.stock}" value="${i.qty}" data-q="${esc(i.id)}" aria-label="Quantity">
      <span>$${(p.price * i.qty).toFixed(2)}</span><button type="button" data-rm="${esc(i.id)}">Remove</button></div>`; }).join("");
    const ship = sub >= d.free_over ? 0 : d.shipping;
    box.innerHTML += `<p>Subtotal $${sub.toFixed(2)} · Shipping $${ship.toFixed(2)}</p><p class="total">Total $${(sub + ship).toFixed(2)}</p>`;
    document.getElementById("cart-json").value = JSON.stringify(c);
  }
  box.addEventListener("change", e => { const id = e.target.dataset.q; if (!id) return;
    const c = get(), i = c.find(x => x.id === id); i.qty = Math.min(by[id].stock, Math.max(1, parseInt(e.target.value) || 1)); save(c); draw(); });
  box.addEventListener("click", e => { const id = e.target.dataset.rm; if (id) { save(get().filter(x => x.id !== id)); draw(); } });
  draw();
});
badge();
