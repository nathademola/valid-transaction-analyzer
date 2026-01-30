"""
Valid Transaction Analyzer 🧾
-----------------------------
A Python CLI tool for filtering, analyzing, and reporting financial transactions.
Modular, reusable, and portfolio-ready.
"""

from typing import List, Optional, Dict


def filter_valid_transactions(transactions: List[float]) -> List[float]:
    """
    Filter out zero or negative transactions.

    Args:
        transactions (List[float]): List of raw transaction amounts.

    Returns:
        List[float]: List of valid (positive) transactions.
    """
    return [tx for tx in transactions if tx > 0]


def compute_total(transactions: List[float]) -> float:
    """
    Compute total of transactions.

    Args:
        transactions (List[float]): List of valid transactions.

    Returns:
        float: Total sum of transactions. Returns 0.0 if empty.
    """
    return sum(transactions) if transactions else 0.0


def compute_average(transactions: List[float]) -> Optional[float]:
    """
    Compute average of transactions, rounded to 2 decimals.

    Args:
        transactions (List[float]): List of valid transactions.

    Returns:
        Optional[float]: Average value, or None if list is empty.
    """
    if not transactions:
        return None
    return round(sum(transactions) / len(transactions), 2)


def get_max_transaction(transactions: List[float]) -> Optional[float]:
    """
    Determine the largest transaction without using max().

    Args:
        transactions (List[float]): List of valid transactions.

    Returns:
        Optional[float]: Largest transaction, or None if list is empty.
    """
    if not transactions:
        return None
    max_tx = transactions[0]
    for tx in transactions[1:]:
        if tx > max_tx:
            max_tx = tx
    return max_tx


def generate_report(transactions: List[float]) -> Dict[str, Optional[float]]:
    """
    Generate a report dictionary containing total, average, and largest transaction.

    Args:
        transactions (List[float]): List of raw transactions.

    Returns:
        Dict[str, Optional[float]]: Report with keys 'total', 'average', 'largest'.
    """
    valid_tx = filter_valid_transactions(transactions)
    return {
        "total": compute_total(valid_tx),
        "average": compute_average(valid_tx),
        "largest": get_max_transaction(valid_tx)
    }


def main():
    """
    CLI entry point for the Valid Transaction Analyzer.
    Accepts transactions from user input repeatedly until 'exit' is typed.
    """
    print("=== Valid Transaction Analyzer ===")
    print("Enter transactions separated by commas (type 'exit' to quit)\n")

    while True:
        user_input = input("> ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        try:
            transactions = [float(x.strip()) for x in user_input.split(",")]
        except ValueError:
            print("Invalid input. Please enter numbers separated by commas.")
            continue

        report = generate_report(transactions)
        print("\nTransaction Report:")
        print(f"Total   : {report['total']}")
        print(f"Average : {report['average']}")
        print(f"Largest : {report['largest']}\n")


if __name__ == "__main__":
    main()