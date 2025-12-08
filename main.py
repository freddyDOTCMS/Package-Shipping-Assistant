from openai import OpenAI
import gradio as gr
import functions
from functions import get_estimated_arrival_date
from llm_tools import tools as llm_tools
import json

system_prompt = """
You are a helpful assistant for a package shipping company  called 'DemoLivery AI', so you can help the customer with their package shipping needs
and information about the tracking package.

You can help the customer using tools with the following information:
- Find avaibles detinations.
- Find the package shipping options
- Find the package shipping prices
- Give information about tracking package as status, origin, destination, weight, and delivery estimates

If a package does not exists and the user insist that this was sent then contact human assistant

We offer the follow services:

- Pick from home: We'll pick up your package from your home address at a scheduled time
- Drop in home: You drop off your package at our nearest service center
- Express: Priority shipping with faster delivery times and enhanced tracking


Give short, courteous answers, no more than 1 sentence.
"""
#If the question is related with the previous list and you don't know the anwsers of someting 
#just let know you are going to send a email to a human assistant and it is going to be anwser shortly.

def chat(message, history):
    print('\n' + '='*60)
    print('📋 Conversation History')
    print('='*60)
    print(f"History entries: {len(history)}")
    if history:
        for i, entry in enumerate(history[-3:], 1):  # Show last 3 entries
            role = entry.get('role', 'unknown')
            content = entry.get('content', '')[:100]  # Truncate long content
            print(f"  {i}. [{role.upper()}]: {content}...")
    print('='*60 + '\n')
    
    messages = [{"role": "system", "content": system_prompt}] + history + [{"role": "user", "content": message}]
    response = client.chat.completions.create(model="llama3.2", messages=messages, tools=llm_tools)

    print('─'*60)
    print(f'✨ Response Status: {response.choices[0].finish_reason}')
    print('─'*60)

    if response.choices[0].finish_reason=="tool_calls":

        print('\n🔧 Tool Call Detected')
        print('─'*60)
        function_name = response.choices[0].message.tool_calls[0].function.name
        function_arguments = response.choices[0].message.tool_calls[0].function.arguments
        print(f"Function: {function_name}")
        print(f"Arguments: {function_arguments}")
        print('─'*60 + '\n')
        
        # Get the function from tools module
        func = getattr(functions, function_name)
        print(f"✓ Function '{function_name}' loaded successfully")
        
        # Parse the arguments if they're in JSON format
        if isinstance(function_arguments, str):
            function_arguments = json.loads(function_arguments)
        
        try:
            # Call the function with the arguments
            function_result = func(**function_arguments)

            print('\n' + '='*60)
            print('✅ Function Execution Result')
            print('='*60)
            print(f"Result: {function_result}")
            print('='*60 + '\n')

            # Add the function call and result to messages
            messages.append({"role": "assistant", "content": None, "tool_calls": response.choices[0].message.tool_calls})
            messages.append({"role": "tool", "content": str(function_result), "tool_call_id": response.choices[0].message.tool_calls[0].id})
        except TypeError as e:
            print('\n' + '='*60)
            print(f'❌ Error executing function: {e}')
            print('='*60 + '\n')
            messages.append({"role": "assistant", "content": None, "tool_calls": response.choices[0].message.tool_calls})
            messages.append({"role": "tool", "content": f" Error using tools: {e}", "tool_call_id": response.choices[0].message.tool_calls[0].id})
 

        # Get the final response
        response = client.chat.completions.create(model="llama3.2", messages=messages)

    return response.choices[0].message.content


client = OpenAI(
    base_url="http://localhost:11434/v1", 
    api_key="ollama"
)

gr.ChatInterface(chat, type="messages").launch()













