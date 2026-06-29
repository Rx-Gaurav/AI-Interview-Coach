import speech_recognition as sr


def record_answer():

    recognizer = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=30
            )

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        return text

    except sr.UnknownValueError:

        return "Could not understand audio"

    except sr.RequestError:

        return "Speech recognition service unavailable"

    except Exception as e:

        return f"Error: {str(e)}"