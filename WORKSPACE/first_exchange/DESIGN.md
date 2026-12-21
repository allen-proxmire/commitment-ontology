# Starting and sustaining a first exchange

Follow [during hold](../during_hold/DURING_HOLD.md). Keep CO's current rules and grades unchanged. All prices and durations below are model inputs.

1. Give a renewal positive duration. Require a full unit in flight at all times. Charge overlapping flights separately. Check the least stock that can bridge a renewal, and distinguish a supply limit from a poor order of sending.
2. Start with 2.50 free at each existing place, nothing held. Test whether first arrivals can establish the holdings, whether the opening can be driven by one side, and where the first reply comes from. Identify what selects a direction and what must be supplied independently. Vary the first holding cost.
3. Let each end use local events and bounded timers. Allow uncertain flight and engagement durations. Check overlaps, ability to pay, terminal balances and what choice can reach the other side. Compare against timing with hold credit.
4. Try a single bounded running memory for P1 on realized paths. Count the cost of keeping it, let an unannounced private debit disturb the balance estimates, and pay for repair. Separate lifetime, cumulative error, and agreement at different balances.
