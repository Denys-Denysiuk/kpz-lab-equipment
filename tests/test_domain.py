from datetime import date

from lab_equipment.domain import Loan, can_issue, is_valid_loan_period

ISSUED = date(2027, 3, 1)


def make_loan(returned_on: date | None = None) -> Loan:
    return Loan(
        equipment_id=1,
        student_name="Олена Коваль",
        issued_on=ISSUED,
        due_on=date(2027, 3, 8),
        returned_on=returned_on,
    )


def test_loan_for_14_days_is_valid():
    assert is_valid_loan_period(ISSUED, date(2027, 3, 15))


def test_loan_for_15_days_is_invalid():
    assert not is_valid_loan_period(ISSUED, date(2027, 3, 16))


def test_due_date_before_issue_is_invalid():
    assert not is_valid_loan_period(ISSUED, date(2027, 2, 28))


def test_cannot_issue_while_loan_is_active():
    assert not can_issue([make_loan()])


def test_can_issue_when_all_loans_returned():
    assert can_issue([make_loan(returned_on=date(2027, 3, 5))])
