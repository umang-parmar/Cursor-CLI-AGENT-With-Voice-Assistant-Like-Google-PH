#python -m pip install neo4j  
#docs: speech recognition python(geegs for geeks)
import asyncio
import speech_recognition as sr
from openai import AsyncOpenAI
from openai.helpers import LocalAudioPlayer

client = OpenAI()

async def tts(speech: str):
     async with openai.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="coral",
        input="Today is a wonderful day to build something people love!",
        instructions="Speak in a cheerful and positive tone.",
        response_format="pcm",
    ) as response:
        await LocalAudioPlayer().play(response)

def main():
    r = sr.Recognizer() # Speech to Text 

    with sr.Microphone() as source: # Mic Access
        r.adjust_for_ambient_noise(source) # cutting of the background noise 
        r.pause_threshold = 2  # if user stop 2 sec then start recognization 

        SYSTEM_PROMPT = f"""
                You're an expert voice agent. You are given the transcript of what user has said using voice.
                You need to output as if you are an voice agent and whatever you speak will be converted back to audio using AI and played back to user
            """
        messages = [
            {"role":"system","content": SYSTEM_PROMPT}
        ]

        while True:

            print("Speak Something...")
            audio = r.listen(source)

            print("Processing Audio... (STT)")
            stt = r.recognize_google(audio)

            print("You Said:", stt)  #je bolya te text ma print thai gyu now convert it into audio

            messages.append({"role":"user","content":stt})

            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=messages
            )

            print("AI Response",response.choices[0].message.content)
            asyncio.run(tts(speech=response.choices[0].message.content))
main()
 