import google.generativeai as genai
import sys

genai.configure(api_key= "Enter your gemini api key")
model = genai.GenerativeModel(model_name="models/gemini-1.5-flash")#you can change model



#======function for user input====================
def get_user_input():
    return input("You: ")


#=====function for chatbot data sending or getting==========
def get_responses(user_input):
    try:
        response = model.generate_content(user_input)
        return response.text
    except Exception as e:
        return f"Error: {e}"
    


#============funtion for saving the conversations into file==============
def log_convo(user_input, bot_res):
    with open("conversation.txt","a", encoding= "utf-8") as file:
        file.write(f"You: {user_input}\nBot: {bot_res}\n\n")

        

#==============main function calling all upper functions======================
def main():
    print("🤖 Hello! I am your AI chatbot. Type 'bye' to exit.\n")
    while True:
        user_input =  get_user_input()
        if user_input.lower() in ["exit","bye","quit"]:
            sys.exit(f"Bot: Goodbye!")
        
        bot_response = get_responses(user_input)
        print(f"Bot: {bot_response}")
        log_convo(user_input, bot_response)

if __name__ == "__main__":
    main()
