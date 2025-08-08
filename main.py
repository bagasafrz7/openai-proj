from pydantic import BaseModel, Field
from llm import LLM

SYSTEM_PROMPT = """
You are a helpful assistant.
"""

class IsEvent(BaseModel):
    is_contain_event: bool = Field(description="Is this text containing an event?")
    confidence_score: float = Field(description="Confidence score if it contains an event")
    event_name: str = Field(description="Event name if it contains an event")
    event_time: str = Field(description="Event time if it contains an event")
    event_location: str = Field(description="Event location if it contains an event")

def detect_is_contain_event(text: str) -> IsEvent:
    p = LLM("gpt-4.1", temperature=0.7)
    p.add_message(role=p.ROLE_SYSTEM, content=SYSTEM_PROMPT)
    p.add_message(role=p.ROLE_USER, content=f"Does this text contain an event? {text}")
    return p.generate_structured(IsEvent)

def main():
    user_query = input("You: ")
    is_event = detect_is_contain_event(user_query)

    if is_event.is_contain_event:
        print("Event Name: ", is_event.event_name)
        print("Event Time: ", is_event.event_time)
        print("Event Location: ", is_event.event_location)
    else:
        p = LLM("gpt-4.1", temperature=0.7)
        p.add_message(role=p.ROLE_SYSTEM, content=SYSTEM_PROMPT)
        p.add_message(role=p.ROLE_USER, content=user_query)
        print(p.generate())

if __name__ == "__main__":
    main()
