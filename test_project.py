from project import get_responses,log_convo

def test_get_responses():
    user_input = "Hello"
    bot_response = get_responses(user_input)

    assert isinstance(bot_response,str)
    assert len(bot_response) >0

def test_log_convo():
    user_input = "hi\n"
    bot_response = "hello\n\n"
    log_convo(user_input,bot_response)

    with open("conversation.txt","r",encoding= "utf-8") as file:
        content = file.read()
    
    assert f"You: {user_input}" in content
    assert f"Bot: {bot_response}" in content