"""Core expense splitting utilities."""

from typing import Any


def create_group(name: str, members: list[str]) -> dict[str, Any]:
    """Create an expense group with unique non-empty member names."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Group name cannot be empty.")
    cleaned_members = [m.strip() for m in members if m.strip()]
    if len(cleaned_members) < 2:
        raise ValueError("At least two members are required.")
    return {"name": clean_name, "members": cleaned_members, "expenses": []}


def add_expense(
    group: dict[str, Any],
    payer: str,
    amount: float,
    description: str = "",
) -> dict[str, Any]:
    """Record a shared expense paid by one group member."""
    if payer not in group["members"]:
        raise ValueError(f"Unknown member: {payer}")
    if amount <= 0:
        raise ValueError("Expense amount must be positive.")
    entry = {
        "payer": payer,
        "amount_cents": round(amount * 100),
        "description": description.strip(),
    }
    group["expenses"].append(entry)
    return entry


def calculate_balances(group: dict[str, Any]) -> dict[str, float]:
    """Calculate net balance per member in dollars (positive means owed money)."""
    members = group["members"]
    net_cents = {m: 0 for m in members}
    count = len(members)
    for exp in group["expenses"]:
        total_cents = exp["amount_cents"]
        share, remainder = divmod(total_cents, count)
        net_cents[exp["payer"]] += total_cents
        for idx, member in enumerate(members):
            owed = share + (1 if idx < remainder else 0)
            net_cents[member] -= owed
    return {m: round(cents / 100.0, 2) for m, cents in net_cents.items()}
