class SpendingDetective:
    name = "🕵️ Spending Detective"

    def investigate(self, df, category_totals):
        flags = []

        # duplicate merchant+amount on same day = possible double charge
        dupes = df[df.duplicated(subset=["merchant", "amount", "date"], keep=False)]
        if not dupes.empty:
            for _, row in dupes.drop_duplicates(subset=["merchant", "date"]).iterrows():
                flags.append(f"Duplicate charge from {row['merchant']} of ₹{row['amount']:.0f} on {row['date'].date()} — check for double billing.")

        # subscription overload
        subs = df[df["category"] == "Subscription"]
        if len(subs) >= 2:
            flags.append(f"You have {len(subs)} active subscriptions totaling ₹{subs['amount'].sum():.0f}/month. Audit for unused ones.")

        # category spike vs average
        avg = category_totals.mean()
        for cat, amt in category_totals.items():
            if amt > avg * 1.8:
                flags.append(f"'{cat}' spend (₹{amt:.0f}) is unusually high compared to your other categories.")

        if not flags:
            finding = "No major leaks detected. Spending looks clean."
        else:
            finding = f"{len(flags)} issue(s) found during investigation."

        return {
            "agent": self.name,
            "finding": finding,
            "recommendation": "Cancel unused subscriptions and dispute duplicate charges." if flags else "No action needed.",
            "flags": flags,
        }