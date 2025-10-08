memory_db = {}
def set_inc_key(key, field, value):
    # try:
    if key not in memory_db:
        values = []
        value = {
            field: int(value)
        }
        values.append(value)
        memory_db[key] = values
        return value[field]
    else:
        temp_key = memory_db[key]
        if any(field in each for each in temp_key):
            for values in temp_key:
                ky = list(values.keys())[0]
                if field == ky:
                    current_value = values[field]
                    new_value = int(current_value + int(value))
                    values[field] = new_value
                    return str(new_value)
        else:
            value = {
                field: int(value)
            }
            temp_key.append(value)
            return value[field]

    
def get_key(key, field):
    temp_key = memory_db.get(key)
    # print(memory_db)
    
    if temp_key:
        if any(field in each for each in temp_key):
            for values in temp_key:
                ky = list(values.keys())[0]
                if field == ky:
                    return str(values[field])
            # temp_field = temp_key.get(field)
            # if temp_field:
            #     return str(temp_field)
        else:
            return ""
    else:
        return ""
    
def delete_key(key, field):
    temp_key = memory_db.get(key)
    
    if temp_key:
        if any(field in each for each in temp_key):
            for values in temp_key:
                if field == values.key:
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
        print("current db: {}, query: {} and response: {}\n".format(memory_db, query, response))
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