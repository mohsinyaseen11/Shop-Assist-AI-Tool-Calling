from google import genai
from google.genai import types
from dotenv import load_dotenv
import os


load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=api_key)



orders_database={
    "A001":{
        "customer":"Ali",
        "product_id":"p101",
        "Quantity":1,
        "Status":"Shipped",
        "Amount":2500,
        "delivery_date":"2026-11-20"
    },
    
     "A002":{
            "customer":"Ahmed",
            "product_id":"p102",
            "Quantity":2,
            "Status":"Delivered",
            "Amount":5000,
            "delivery_date":"2026-11-19"
        },
     
      "A003":{
             "customer":"Raza",
             "product_id":"p103",
             "Quantity":1,
             "Status":"Processing",
             "Amount":4500,
             "delivery_date":"2026-11-10"
         },
      
      "A004":{
                   "customer":"fatima",
                   "product_id":"p104",
                   "Quantity":3,
                   "Status":"Cancelled",
                   "Amount":3500,
                   "delivery_date":"2026-11-22"
               },
      
      "A005":{
                         "customer":"kainat",
                         "product_id":"p105",
                         "Quantity":2,
                         "Status":"Out for delivery",
                         "Amount":5000,
                         "delivery_date":"2026-11-19"
                     },
    
}





product_database={
    "p101":{
        "product":"Wireless Mouse",
        "Category":"Electronics",
        "price":2500,
        "stock":15
    },
    
     "p102":{
            "product":"Keyboard",
            "Category":"Electronics",
            "price":5000,
            "stock":25
        },
     
     "p103":{
                 "product":"Headphones",
                 "Category":"Electronics",
                 "price":4500,
                 "stock":35
             },
     
     "p104":{
                      "product":"Water Bottle",
                      "Category":"Accessories",
                      "price":3500,
                      "stock":5
                  },
     
      "p105":{
                           "product":"Smart Watch",
                           "Category":"Electronics",
                           "price":5000,
                           "stock":50
                       },
    
}





Refund_policy={
    "Delivered order":"refund request allowed",
    "Shipped order":"refund request allowed nahi",
    "Processing order":"cancellation/refund allowed",
    "Cancelled order":"already cancelled, further refund eligibility nahi",
    "Out for delivery":"refund request allowed nahi",
    "Unknown Order ID":"Not Found"
}






def lookup_order_status(order_id):
    if order_id in orders_database:
        return orders_database[order_id]
    
    else:
        return "Order Id not Found"
    




def get_product_info(product_id):
    if product_id in product_database:
        return product_database[product_id]
    else:
        return "Product not found"
        
        




def check_refund_eligibility(order_id):
    if order_id in orders_database:
        if orders_database[order_id]["Status"]=="Delivered":
            return "Refund Allowed"
        
        elif orders_database[order_id]["Status"]=="Shipped":
            return "Refund not allowed"
        
        elif orders_database[order_id]["Status"]=="Processing":
            return "Cancellation/refund allowed"
        
        elif orders_database[order_id]["Status"]=="Cancelled":
            return "Already cancelled"
        
        elif orders_database[order_id]["Status"]=="Out for delivery":
            return "Refund not allowed"
        
    else:
        return "Order not found"   
        
        






lookup_order_status_information={
    "name":"lookup_order_status",
    "description":"check order with the help of id",
    "parameters":{
        "type":"object",
        "properties":{
            "order_id":{
                "type":"string"
            }
        },
        "required":["order_id"]
    }
}




get_product_info_information={
    "name":"get_product_info",
    "description":"Product information with the help of product id",
    "parameters":{
        "type":"object",
        "properties":{
            "product_id":{
                "type":"string"
            }
        },
        "required":["product_id"]
    }
}






check_refund_eligibility_information={
    "name":"check_refund_eligibility",
    "description":"check refund eligibility with the help of some conditions",
    "parameters":{
        "type":"object",
        "properties":{
            "order_id":{
                "type":"string"
            }
            
        },
        "required":["order_id"]
    }
}




tool=types.Tool(
    function_declarations=[lookup_order_status_information,get_product_info_information,check_refund_eligibility_information]
)





config=types.GenerateContentConfig(
    tools=[tool]
)




response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="order id A002 check kro or is ka refund b or product id p101 b product do",
    config=config
)

function_response=[]

for tool_calling in response.function_calls:
    
    if tool_calling.name=="lookup_order_status":
        result=lookup_order_status(
            tool_calling.args["order_id"]
            )
        
    elif tool_calling.name=="get_product_info":
        result=get_product_info(
            tool_calling.args["product_id"]
            )
    
    
    elif tool_calling.name=="check_refund_eligibility":
        result=check_refund_eligibility(
            tool_calling.args["order_id"]
            )
    else:
        result = "Unknown function"
        
    function_response.append(
        types.Part.from_function_response(
            name=tool_calling.name,
            response={
                "result":result
            }
            )
        ) 
    
    








final_response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[
        types.Content(
            role="user",
            parts=[types.Part.from_text(text="order id A002 check kro or is ka refund b or product id p101 b product do")],
            
        ),
        response.candidates[0].content,
        
        types.Content(
            role="user",
            parts=function_response
        )
    ],
    config=config
)


print(final_response.text)