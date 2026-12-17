# ASK.md

Fill this in before you write any B2 code.

List up to five questions you would ask the product owner about B2 (the access check and the
cost-tagging check). Next to each one, write the assumption you'll build on until you get an
answer.

| # | Question | Assumption I'll make |
|---|---|---|
| 1 | Can a Property Manager view reports for every property in their landlord account, or only properties assigned to them? | Every property in their account. The model has no per-property assignment. |
| 2 | If a tenant moves to a property under a different landlord account, who can view their existing screening report? | Only the account that owns the tenant's current property. The report has no landlord account of its own, so access follows the tenant. |
| 3 | Does anyone other than a Property Manager need access to reports, such as landlords or Haven support staff? | No. Only Property Managers are in scope, and anything that can't be verified is denied. |
| 4 | How should we tag resources shared by several landlord accounts, such as the MLS feed sync? Is there an approved shared value or exemption? | No exemptions. Every taggable resource being created or updated needs a `landlord_account_id`, or the check fails. |
| 5 | Must `landlord_account_id` match a real landlord account, or is any non-blank value enough? | Any non-blank value passes. The plan has no list of valid accounts to check against. |
