from backend import db_helper

def test_fetch_expenses_for_date_15aug():
    expenses = db_helper.fetch_expenses_for_date("2024-08-15")
    assert len(expenses) == 1
    assert expenses[0]['amount'] == 10
    assert expenses[0]['category'] == 'Shopping'
    assert expenses[0]['notes'] == 'Bought potatoes'


def test_fetch_expenses_for_date_02aug():
    expenses = db_helper.fetch_expenses_for_date("2024-08-02")
    assert len(expenses) == 6
    assert expenses[0]['amount'] == 50
    assert expenses[1]['amount'] == 150
    assert expenses[0]['category'] == 'Entertainment'
    assert expenses[1]['category'] == 'Shopping'
    assert expenses[0]['notes'] == 'Movie tickets'


def test_fetch_expenses_for_date_invalid_date():
    expenses = db_helper.fetch_expenses_for_date("9999-08-15") 
    assert len(expenses) == 0

def test_fetch_expense_summary():
    expense = db_helper.fetch_expense_summary("2024-08-02" ,"2024-08-05")
    assert len(expense) == 5
    assert expense[0]['category'] == 'Entertainment'
    assert expense[1]['category'] == 'Shopping'
    assert expense[0]['total'] == 225
    assert expense[1]['total'] == 670

def test_fetch_expense_summary_invalid_range():
    summary = db_helper.fetch_expense_summary("2099-01-01", "2099-12-31")
    assert len(summary) == 0    

