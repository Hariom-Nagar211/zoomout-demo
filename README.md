# Corner Shop: a Zoomout demo

A small online store, made to show [Zoomout](https://github.com/Hariom-Nagar211/Zoomout) at work. Shoppers browse products, fill a cart, place an order and pay by card.

The repo already has its Zoomout map in `.codemap/`, so you can open it straight away:

| Area | What it does |
|------|--------------|
| **Storefront** (`frontend/`) | TypeScript pages: products, cart, checkout, orders |
| **Shop API** (`backend/app/`) | FastAPI backend: products, orders, payments |
| **Database** (`backend/app/db/`) | SQLite tables for products, orders and payments |
| **Payment Provider** (`backend/app/payments/provider.py`) | Client for PayGate, the outside card service |

## See Zoomout in action

1. Install Zoomout: the plugin for your AI coding assistant and the VS Code panel (see the [Zoomout README](https://github.com/Hariom-Nagar211/Zoomout#quick-start)).
2. Open this folder in VS Code and run `Zoomout: Open Map`.
3. Ask your AI assistant:

   > Add refunds: a paid order can be refunded from its order page. Refund the card through PayGate and mark the order refunded.

4. Watch the map. The turn touches the order page, the Orders and Payments modules, and the Payment Provider, and each one lights up. Double-click into an area, select a box and press **Show diff** to see exactly what changed. Press **Keep** when you've reviewed it.

## Start over

The demo begins at the tag `demo-start`. To undo the AI's changes and try again:

```
git reset --hard demo-start
git clean -fd
```

Then press **Keep** in the Zoomout panel to clear the old highlights.

## Run the shop (optional)

You don't need to run the shop to use the demo, but it does work:

```
cd backend
python -m venv .venv
.venv/Scripts/activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

In a second terminal:

```
cd frontend
npm install
npm run dev
```

Card payments go to `https://api.paygate.example`, which doesn't exist, so paying fails unless you point `PAYGATE_URL` at a test server. Backend tests (`pytest` in `backend/`) replace the payment service with a stand-in.
