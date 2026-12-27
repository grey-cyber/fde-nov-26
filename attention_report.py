from pathlib import Path
import csv
import json
from datetime import date



## Variables and Types
case_id = "C-1002" ## DataType: String
days_late = 3 # INTEGER
is_open = False # Boolean (True/False)
note = None # Similar to Null in Java

# print("case_id: " + case_id)
# print("days_late: " + str(days_late))
# print("days_late: " , days_late)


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

# print("dict: ", case_dict)



# print("orderId: ", case_dict["order_id"])
# print("orderId: ", case_dict.get("note"))




## A batch : List of dictionaries.
# [1,2,3,4,5]






# LIST
cases = [
    { "case_id" : "C-1002", "order_id" : "O-5002", "order_status" : "SHIPPED", "days_late": 3 },
    { "case_id" : "C-1002", "order_id" : "O-5002", "order_status" : "DELIVERED", "days_late": 0 },
    { "case_id" : "C-1004", "order_id" : "O-5004", "order_status" : "PROCESSING", "days_late": 2 }
]



## DECISION AND LOOPS
flag_count = 0
for case in cases:
    if case["order_status"] != "DELIVERED" and case["days_late"] > 0:
        print(case["case_id"], " NEEDS ATTENTION: ", case["days_late"], " running late!")
        flag_count +=1
    

## Functions in Python

def needs_attention(case, as_of):
    if case["order_status"] in CLOSED_STATUS:
        return False, "CLOSED"
    if days_overdue(case["promised_date"], as_of) >0:
        return True, "OVERDUE_NOT_CLOSED"
    ## now: order is not DELIVERED but not delayed as well!!
    return False, "ON_TIME"

# boolean_value1,str_value1 =  needs_attention(cases[0])
# boolean_value2,str_value2 =  needs_attention(cases[1])




def count_needs_attention(cases):
    flag_count = 0
    for case in cases:
        result_boolean, str_value = needs_attention(case)
        if result_boolean:
            flag_count +=1
    return flag_count








DATA_DIR = Path("data")
#print(DATA_DIR/"cases.csv")
is_present = (DATA_DIR/"cases.csv").exists()
#print(is_present)
#print(Path.cwd())


# Open the file:
with open(DATA_DIR/"cases.csv",newline="", encoding="utf-8") as f:
    cases = list(csv.DictReader(f))

with open(DATA_DIR/"notes.json", encoding="utf-8") as f:
    notes = json.load(f)






# #1. Slicing --> "show me just the first three cases from your csv"

# print(cases[1:4])


# #3. Set: "which status appear in this batch?"

# statuses = set()
# for case in cases:
#     statuses.add(case["order_status"])

# print(statuses)



# #3. Tuple and unpacking: "keep two Ids together, then split them"
# pair = (cases[1]["case_id"], cases[1]["order_id"]) # ()
# case_id, order_id = pair

# # coordinates = (10,20)
# # employee = (101,"Yash", 50.000)

# print(type(pair))



# ## zip: "Iterate over two lists side by side......"

# case_ids = []
# status_list = []

# for case in cases:
#     case_ids.append(case["case_id"])
#     status_list.append(case["order_status"])

# other_list = [1,2,3,4,5]

# for cid,status,oth in zip(case_ids, status_list,other_list):
#     print(cid,status,oth)



## hadling errors

## Task: calculate days_late from the promised_date

promised = date.fromisoformat("2025-03-07")



BATCH_DATE = date(2025,3,10)
CLOSED_STATUS = {"DELIVERED", "CANCELLED"}

def days_overdue(promised_date_text, as_of):
    promised = date.fromisoformat(promised_date_text)
    return (as_of - promised).days #subtracting 2 variables


results =[]

for case in cases:
    flag, reason = needs_attention(case,BATCH_DATE)
    results.append({
        "case_id": case["case_id"],
        "needs_attention": flag,
        "reason": reason
    })

print(results)



## Save the result to another file!!

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)


with open(OUTPUT_DIR/"attention_report.json", "w", encoding="utf-8") as f:
    json.dump(results,f,indent=2)

flagged_count= 0
for r in results:
    if r["needs_attention"]:
        flagged_count +=1
        print(f"{r['case_id']}: {r['reason']}")

print(f"{flagged_count} of {len(results)} cases need attention")





