memory_db = {}
def set_inc_key(key, field, value):
    # try:
    if key not in memory_db.keys():
        memory_db[key] = {
            field: int(value)
        }
        return value
    else:
        temp_field = memory_db[key]
        if field in temp_field.keys():
            current_value = temp_field[field]
            new_value = int(current_value + int(value))
            temp_field[field] = new_value
            memory_db[key] = temp_field
        
            return str(new_value)
        else:
            temp_field = {field: int(value)}
            # print(temp_field)
            memory_db[key] = temp_field
            # print(memory_db)
            return value
                
    # except:
    #     print("key: {}, field: {}, value: {}\n DB: {}".format(key, field, value, memory_db))
    
def get_key(key, field):
    temp_key = memory_db.get(key)
    # print(memory_db)
    
    if temp_key:
        temp_field = temp_key.get(field)
        if temp_field:
            return str(temp_field)
        else:
            return ""
    else:
        return ""
    
def delete_key(key, field):
    temp_key = memory_db.get(key)
    
    if temp_key:
        temp_value = temp_key.get(field)
        if temp_value:
            del temp_key[field]
            return "true"
        else:
            return "false"
    else:
        return "false"
        
def solution(queries):
    responses = []
    for each in queries:
        query = each[0]
        key = each[1]
        field = each[2]
        
        match query:
            case "SET_OR_INC":
                response = set_inc_key(key, field, each[3])
            case "GET":
                response = get_key(key, field)
            case "DELETE":
                response = delete_key(key, field)
        responses.append(response)
        print("current db: {} and response: {}\n".format(memory_db, response))
    return responses
        

queries = [
 ["SET_OR_INC","worker1","experience","4"], 
 ["SET_OR_INC","worker1","age","25"], 
 ["SET_OR_INC","age","worker1","2"], 

 ["GET","worker1","age"], 
 ["GET","worker1","experience"], 
 ["GET","worker1","height"], 

 ["SET_OR_INC","worker1","height","182"], 
 ["SET_OR_INC","worker1","age","4"], 
 ["SET_OR_INC","worker1","experience","4"], 

 ["GET","worker1","experience"], 
 ["GET","worker1","age"], 
 ["GET","worker1","height"], 
 ["GET","age","worker1"]]

solution(queries)