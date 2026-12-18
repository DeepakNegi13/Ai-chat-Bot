from chat import response

def main() -> str:
  prev_data = [{}]
  while True:
    question = input("Ask the question to the chatbot: ")
    output = response(question,prev_data)
    print(output) 
    order = input('type "exit" for stop the conversation and if you want to continue press "enter": ')                                                                             
    if order == "exit":
      break
    pair = {
      question:output
    }
    prev_data.append(pair)
    print()
if __name__=="__main__":
  main()