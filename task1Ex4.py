

def function_to_records(data):
    new_data = {}
    for inner_key, inner_value in data.items():
        print(f"  Inner Key: {inner_key}, Inner Value: {inner_value}")
        


        


students = {'name': ['Joe', 'Pia', 'Even', 'Abdul'], 
 'age': [22, 24, 21, 23],
 'phone': ['12345678', '23456789', '34567890', '45678901']}

function_to_records(students)