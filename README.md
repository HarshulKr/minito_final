# Minito — Multi-Store Quick-Commerce Platform

Minito is a quick-commerce fulfillment platform built around localized "dark stores."
A customer's cart can span several stores, and checkout splits it into one order per
store so each branch manager only ever sees their own fulfillment queue. Wallet
balances, inventory, and delivery-partner assignment all move within a single
transaction, so a failed checkout leaves nothing half-applied.

**Live demo:** _(link goes here once deployed)_

## What it does

### Multi-store order splitting

At checkout the backend looks up each cart item against per-store inventory, groups
the fulfillable items by store, and creates a separate order per store. Items that no
store can fulfill are reported back as `unfulfilled` rather than failing the whole
checkout. The customer's wallet is debited once for the combined total, and each
store manager's wallet is credited their share, with a matching row in
`wallettransfers` for every leg.

### Concurrency handling

Two race conditions get explicit treatment, both worth reading in
[`routes/order.py`](backend/routes/order.py) and
[`routes/delivery.py`](backend/routes/delivery.py):

**Overselling the last unit.** Stock is deducted with a guarded update — the
`WHERE` clause carries `Quantity >= <amount being deducted>`. If a concurrent
checkout already took the last unit, the update matches zero rows, and the whole
checkout rolls back instead of driving stock negative.

**Two riders claiming one order.** `/delivery/accept-order` takes a `SELECT … FOR
UPDATE` on the order row before assigning it. The second rider blocks until the
first commits, then sees a non-null `DeliveryPartnerID` and gets a 409.

Every write path is wrapped in a transaction that either commits or rolls back, and
the request teardown rolls back anything left uncommitted.

### Four user roles

Customer (browse, cart, wallet, order history), Store Manager (inventory, restock,
expiry disposal, flash sales, order status), Delivery Partner (claim orders, track
earnings), and Admin (cross-store analytics, user and catalog management). Each role
gets its own dashboard and its own set of API routes.

### Inventory lifecycle

Per-store stock levels with low-stock alerts, restocking, expiry-driven disposal,
flash-sale pricing, and product combos.

## Tech stack

- **Backend:** Python / Flask, organized as one Blueprint per role
- **Database:** MySQL
- **Frontend:** React (Create React App) with Ant Design
- **Deployment:** gunicorn behind the host's proxy; configuration via environment variables

## Running it locally

**1. Database**

```bash
mysql -u root -p < Dump20260415.sql
```

**2. Backend**

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env        # then fill in your MySQL password
python app.py               # serves on http://localhost:5000
```

`GET /health` returns the service status and confirms the database connection.

**3. Frontend**

```bash
cd frontend
npm install
npm start                   # serves on http://localhost:3000
```

The frontend reads `REACT_APP_API_URL` to find the backend. With nothing set it
defaults to port 5000 on whatever host is serving the page, which is what you want
for local development.

## Deploying

The backend needs `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`, and
`CORS_ORIGINS` set as environment variables (see `backend/.env.example`), and runs
via the included `Procfile`. The frontend needs `REACT_APP_API_URL` pointing at the
deployed backend at build time. No credentials are read from source.

## Known limitations

Worth being upfront about, since these are the next things to build rather than
things that are quietly broken:

- **Authentication is identity-only.** Login looks a user up by email and role; there
  is no password check and no session token, and routes do not verify the caller's
  role. This was a database-course project where the schema and transaction handling
  were the focus. Real authentication and per-route authorization are the top item on
  the roadmap.
- **No automated tests.** The critical paths (checkout, cancellation, order claiming)
  are the ones that most need them.
- **Delivery partner assignment picks the first available partner** at the store
  rather than routing by distance or load.

## Database schema

Twenty tables. The ones that carry the core flows:

| Table | Role |
|---|---|
| `customer` | Profiles and wallet balances |
| `darkstore` | Store locations |
| `storeinventory` | Per-store stock levels |
| `orders` / `orderitem` | Orders, split by store, and their line items |
| `storemanager` | Managers and their wallet balances |
| `deliverypartner` | Riders and `is_available` state |
| `wallettransfers` | Ledger of customer-to-manager money movement |
| `products` / `category` | Catalog, including flash-sale pricing |
| `combos` / `custombaskets` | Product bundles |
