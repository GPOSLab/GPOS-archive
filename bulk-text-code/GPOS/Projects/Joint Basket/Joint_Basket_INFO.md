# JOINT BASKET — PROJECT INFO

## Project Name
Joint Basket

## Status
🟡 STARTED — Sacrificial v0.1 planning

## Core Idea
A shared household shopping basket that lets several people add products from different stores without sharing passwords, payment details, or retailer accounts.

## Main Use Case
One family member sees something they want to buy and sends it to Joint Basket.

Joint Basket stores:
- Product link
- Product name
- Store
- Price if available
- Quantity
- Who added it
- Note/comment
- Status

The designated buyer reviews the shared basket and chooses what to purchase.

## Roles

### Contributor
Can:
- Add items
- Edit their own item
- Remove their own item
- Add notes/comments
- See basket status

Cannot:
- Purchase through another person's retailer account
- Delete other people's items unless granted permission

### Buyer / Owner
Can:
- See all items
- Approve / decline items
- Remove any item
- Mark items as purchased
- Open the retailer link for checkout
- Manage household members

## Sacrificial v0.1

### Must Have
1. Two or more household members
2. One shared basket
3. Add item manually
4. Android Share → Joint Basket
5. Store the original retailer URL
6. Item ownership
7. Buyer / owner role
8. Remove own item
9. Owner can remove any item
10. Status:
   - Wanted
   - Approved
   - Bought
   - Declined
11. Open item in retailer app/browser
12. Cloud sync between phones

### Nice Later
- Quantity
- Priority
- Comments
- Duplicate detection
- Price history
- Multiple baskets
- Notifications
- Multiple retailers
- Household spending limits
- Wish-list mode
- Gift/private item mode
- Bounded retailer automation

## Explicit Non-Goals for v0.1
- No Amazon password sharing
- No stored retailer credentials
- No credit-card storage
- No automatic purchase
- No checkout automation
- No scraping required
- No Amazon API dependency
- No Universal Finger dependency
- No Grandpa dependency if avoidable

## Initial Technical Shape

Phone A / Phone B
        ↓
   Joint Basket App
        ↓
     Supabase
        ↓
 Shared household basket

Retailer purchase stays outside Joint Basket:

Joint Basket → Open retailer → Buyer completes checkout

## Core Data Objects

### Household
- household_id
- name
- created_by

### Member
- member_id
- household_id
- display_name
- role: contributor | buyer | owner

### Basket Item
- item_id
- household_id
- added_by
- url
- retailer
- title
- price
- quantity
- note
- status
- created_at
- updated_at

## Safety / Permission Rules
- A contributor can modify only their own items by default.
- Buyer/owner can modify basket status.
- Owner can remove any item.
- Retailer credentials never enter Joint Basket.
- Payment happens only on the retailer's own checkout.
- No silent purchases.
- No automated spending.

## First Proof Target
Two phones can join one household.

Phone 1:
1. Shares an Amazon product link into Joint Basket.
2. Item appears in the shared basket.

Phone 2:
3. Sees the same item.
4. Marks it Approved.
5. Opens the Amazon link.

Phone 1:
6. Immediately sees the Approved status.

If this works, Sacrificial Joint Basket v0.1 has proven its core value.

## Current Build Direction
Phone-first.
Cloud-first.
Grandpa avoided unless absolutely required.

## Next Build Step
Create the v0.1 data model and a minimal mobile UI:
- Basket screen
- Add/share item screen
- Member identity
- Item status controls
