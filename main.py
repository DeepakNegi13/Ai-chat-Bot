import chat

def main():
  question = input("Ask the question to te chatbot: ")
  response = chat.response(question)
  return response

if __name__ == "__main__":
  while True:
    response = main()
    print("response : " + response)
    order = input('type "exit" for stop the conversation and if you want to continue press "enter": ')
    if order == "exit":
      break