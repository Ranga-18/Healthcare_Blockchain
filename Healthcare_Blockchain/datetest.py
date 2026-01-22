import datetime
def to_datetime(datestring):  
    
    
    return datetime.datetime.strptime(datestring, '%d-%b-%Y %H:%M:%S')
print(to_datetime('12-Nov-2024 23:29:11'))