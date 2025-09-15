import gradio as gr
import whisper

def transcribe_audio(audio_file):
    model = whisper.load_model("base")
    result = model.transcribe(audio_file)
    return result["text"]


def main():
    audio_input = gr.Audio(sources="upload", type="filepath") #sources et non +source
    output_text = gr.Textbox() # mises a jour: gradio ne prend plus inputs et outputs
    
    iface = gr.Interface(fn=transcribe_audio, inputs=audio_input, 
                         outputs=output_text, title="Audio Transcription App",
                         description="Upload an audio file and hit the 'Submit'\
                             button")
    
    iface.launch()
    

if __name__ == '__main__':
    main()
