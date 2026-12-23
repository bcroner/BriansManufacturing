# Orders and NOMGR, version 0.1

Every order is paid for in [NOMGR](https://github.com/bcroner/nomgr) barter credits. A member of a NOMGR private, competitive startup government receives a regular citizen stipend of credits and can spend it at any BriansManufacturing facility.

## 1. Example

A member orders groceries from the neighborhood $100M facility:

1. The app shows what the facility can make today and the credit price of each item.
2. The member picks cheese squares, yogurt and a Gummy Roll, and a pickup time.
3. NOMGR **holds** the credits. The facility reserves ingredients and line time.
4. The lines run, each batch passes its hard stops, and the order goes to a locker.
5. The member collects it. The credits move to the facility and the order closes.
6. If a batch fails, the credits return automatically.

For a phone or a car, the same order splits into steps sent to different levels. `tools/route.py` works out which.

## 2. Order states

| State | Credits | Moves on when |
|---|---|---|
| Quoted | Untouched | Member accepts before the quote expires |
| Held | Reserved | Facility confirms materials and time |
| Making | Reserved | Every step and hard stop is recorded |
| Ready | Reserved | Collected or delivered |
| Closed | Paid | |
| Cancelled or failed | Returned | |

Orders are refused if the product is held, the member fails a required age check, or the facility cannot do the last step. Quotes list anything brought in from another level.

**Privacy:** the facility sees the order, pickup code and allergies the member chooses to share. It does not need a name.

## 3. How it maps to NOMGR today

| Need | In the NOMGR code now? |
|---|---|
| Credits with a value and expiry date | Yes: vouchers have a gold value, valid dates and a repeat interval |
| Trade credits for goods | Yes: offers list what is given and received |
| Stop the same credit being spent twice | Yes: the trade check refuses two offers that give the same unit |
| Check both sides of a trade are equal in value | Not in the trade check; its notes say this must be done separately |
| **Citizen stipend** | **No.** A voucher with a monthly repeat could carry it |
| **Hold, release and return** | **No.** Needed for made-to-order goods |
| **Membership in a startup government** | **No.** Accounts exist, but not which government issued a stipend |

These three missing pieces belong in the NOMGR repository.

## 4. Open questions

1. **What backs the stipend?** NOMGR measures value in gold. Free credits need goods, gold or labor behind them, or prices will rise until they buy little. **[Proposed]** each facility publishes its monthly output, and governments issue stipends only up to the share they have reserved.
2. **Who pays suppliers outside NOMGR?** Machines, flour, aluminum and electricity cost dollars today. Until suppliers accept credits, someone must fund that gap.
3. **Do credits cross governments?** If they compete, facilities need a rule for accepting one another's credits.
4. **Taxes and wages:** in the United States barter is generally taxed at its fair market value, and wage laws still apply. Get professional advice before taking the first order.
