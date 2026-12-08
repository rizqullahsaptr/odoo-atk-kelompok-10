# ATK Order Validation19.0.1.3.0

Depends sale_stock; license LGPL-3. sale.order.action_confirm rejects no product
lines and qty<=0. stock.quant create/write count and Apply require Inventory
Administrator or trusted superuser. stock.picking.button_validate requires
Inventory User or trusted superuser. Active outgoing sales deliveries require
positive Demand and Quantity equal to each move Demand using its UOM rounding.

17rollback regression cases pass on source, test copy, and restored copy. Browser
retest on WH/OUT/00018 rejects qty1/3 for demand2 and accepts2, stock45to43.
Private backup1.3 was restored and checked, including a synthetic attachment.

Scope is full one-step sales deliveries for this simulation. Partial delivery
and backorder can be legitimate standard Odoo workflows; here they conflict
with the chosen blueprint. This addon does not claim exhaustive protection of
edited Demand, post-confirmation order edits, extra moves, scrap, returns,
stock shortages or alternative public actions. See docs/BATASAN.md.
