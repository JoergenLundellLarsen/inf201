import pandas as pd 

dict = [{'name': 'Joe', 'age': 22, 'phone': '12345678'},
 {'name': 'Pia', 'age': 24, 'phone': '23456789'},
 {'name': 'Even', 'age': 21, 'phone': '34567890'},
 {'name': 'Abdul', 'age': 23, 'phone': '45678901'}]

dict_df = pd.DataFrame(dict)

print(f'Gjennomsnitt alder: {dict_df['age'].sum()/len(dict_df['age'])}')
