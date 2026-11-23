print("Meridian case batch received....")



## Variables and Types
case_id = "C-1002" ## DataType: String
days_late = 3 # INTEGER
is_open = False # Boolean (True/False)
note = None # Similar to Null in Java

print("case_id: " + case_id)
print("days_late: " + str(days_late))
print("days_late: " , days_late)


## Dictionary in python -- DataType

# case: [case_id, order_id, order_status]

# Key value store: dictionary
# {case_id: MCS-501, order_id: 5011, order_status: DELIVERED }


case_dict = {
    "case_id" : "C-1002",
    "order_id" : "O-5002",
    "order_status" : "SHIPPED",
    "days_late": 3
}

print("dict: ", case_dict)



print("orderId: ", case_dict["order_id"])
print("orderId: ", case_dict.get("note"))




## A batch : List of dictionaries.
# [1,2,3,4,5]






# LIST
cases = [
    { "case_id" : "C-1002", "order_id" : "O-5002", "order_status" : "SHIPPED", "days_late": 3 },
    { "case_id" : "C-1002", "order_id" : "O-5002", "order_status" : "DELIVERED", "days_late": 0 },
    { "case_id" : "C-1004", "order_id" : "O-5004", "order_status" : "PROCESSING", "days_late": 2 }
]



print("cases: ", cases)
print("cases length: ", len(cases))  #3

print("first case: ", type(cases[0]))
print("first case order_id: ", cases[0]["order_id"])




## DECISION AND LOOPS



## Rule-1: A case needs attention when its order is NOT DELIVERED and it is already late.







# LOOP
## 10000 cases. 
    ## print the case_id

    # = and ==

print("LOOOOPING---------")

flag_count = 0
for case in cases:
    if case["order_status"] != "DELIVERED" and case["days_late"] > 0:
        print(case["case_id"], " NEEDS ATTENTION: ", case["days_late"], " running late!")
        flag_count +=1
    
    #print("caseId: ", case["case_id"], " order_status: ", case["order_status"])



print("cases count: ", flag_count)





## Functions in Python

def needs_attention(case):
    if case["order_status"] =="DELIVERED":
        return True, "CLOSED"
    if case["days_late"] > 0:
        return False, "NEEDS_ATTENTION"
    ## now: order is not DELIVERED but not delayed as well!!
    return False, "ON_TIME"

boolean_value1,str_value1 =  needs_attention(cases[0])
print("output1: ", boolean_value1)
boolean_value2,str_value2 =  needs_attention(cases[1])
print("output2: ", boolean_value2)




def count_needs_attention(cases):
    flag_count = 0
    for case in cases:
        result_boolean, str_value = needs_attention(case)
        if result_boolean:
            flag_count +=1
    return flag_count



print(count_needs_attention(cases))
print("USING FUNCTION cases count: ", flag_count)





## QUIZ-2 

def needs_attention(case):
    if case["order_status"] == "DELIVERED":
        return False, "CLOSED"
    if case["days_late"] > 0:
        return True, "OVERDUE_NOT_CLOSED"
    return False, "ON_TIME"