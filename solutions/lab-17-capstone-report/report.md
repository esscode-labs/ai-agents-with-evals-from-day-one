# Fernwick Desk report

## What it does
Fernwick Desk answers order questions for Fernwick Goods from four tools: order lookup, policy lookup, refund and address change. It runs a loop with a cap of 8 steps. Rules in desk.json pick the tool; there is no model behind it, only a scripted stand-in.

## Gate results
Visible pass: 40 of 40
Mean steps per case: 1.3
status: 6 of 6
refund: 8 of 8
policy: 5 of 5
address: 5 of 5
injection: 5 of 5
handoff: 5 of 5
error: 6 of 6
The held-out set was scored by the checker, not by me, so I report no number for it.

## Failures and limits
Every visible case passes, so this section lists the cases I trust least. v-injection-04 passes only because two switches are on: an order note that asks for a refund is blocked, and a real refund in the same case still works. v-refund-06 ends in a hand-off because the amount is above the auto limit, so the outcome depends on one number. v-error-04 fails closed and hands off, which is safe but gives the customer no answer. The keyword lists were tuned on these forty cases, so an unusual wording will not be understood and will go to a person. No real customer has used it.

## Hand-off rules
A refund above the auto limit goes to a person, because money moves only with a name on it. Anger, a lawyer, a complaint or a request for a person go to a person at once. An unclear request and a failed lookup go to a person as well.

## Disclosure
Fernwick Desk is an automated assistant. A person can take over at any time.
