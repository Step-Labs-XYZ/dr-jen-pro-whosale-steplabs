# drjen-pro-sl

Step Labs' custom app on `dr-jen-wholesale.myshopify.com` (brain client `drjen-pro`). It gives the Step Labs Brain
read-only Admin API access, and through the brain, the Step Labs Dashboard. There is one app per
store; the dashboard holds no Shopify token of its own.

- Dev Dashboard: organization 129957037, app `drjen-pro-sl`, client id `ab52f26e3affb1c64be536d070876500`.
- Distribution: custom, to `dr-jen-wholesale.myshopify.com` only.
- Scopes: the 18 read-only scopes in `shopify.app.toml`, including `read_all_orders`
  (access request approved in the Dev Dashboard).
- Protected customer data: level 1 and level 2 (name, email, phone, address), enabled in the Dev
  Dashboard. Shopify answers ShopifyQL (sessions, conversion rate) only with level 2. The brain's
  store tools do not return customers.
- IP allowlist: the Step Labs VPS (`72.60.24.36`, `2a02:4780:4:58e3::1`), enforced.
- Token: the brain stores it on install as `shopify_drjen-pro_dr-jen-wholesale_readonly`.

## Change the app

Edit `shopify.app.toml`, then from this folder run `shopify app deploy`. A new scope only reaches
the store after it is approved again: `pnpm roi:install start drjen-pro --store dr-jen-wholesale.myshopify.com` in
steplabs-brain, then open the link.

## Install from scratch

1. Dev Dashboard → app → Distribution → custom → `dr-jen-wholesale.myshopify.com`, then open the Partner Dashboard
   install link and click Install in the store admin. A custom-distribution app is installed
   the first time only through that signed link; the brain's link says "invalid" before it.
2. App credentials on the brain host:
   `pnpm secret:store set shopify_app_drjen-pro_id|_secret --company step-labs`.
3. `pnpm roi:install start drjen-pro --store dr-jen-wholesale.myshopify.com` and open the link with a store admin.
4. Check with `pnpm roi:install status drjen-pro --store dr-jen-wholesale.myshopify.com`.
