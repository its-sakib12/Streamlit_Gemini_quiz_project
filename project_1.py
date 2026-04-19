import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image


st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate summary and quizes.")

st.divider()

with st.sidebar:
    st.header("Controls")

    #image
    images = st.file_uploader ("Upload your images.....", 
                      type = ["jpg", 'jpeg', 'png'],
                      accept_multiple_files = True)
    
    # PIL Image
    pil_image = []

    if images:
        for img in images:
            pil_img=Image.open(img)
            pil_image.append(pil_img)
        

    #Image warning

    if images:
        if len(images)>3:
            st.error("Upload at max 3 images.")

        else:
            col = st.columns(len(images))

            st.subheader("Uploaded images.")

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)

    #difficulty

    selected_option = st.selectbox("Enter the difficulty level of your quiz.", 
                                   ('Easy', 'Medium', 'Hard'), 
                                   index = None)

    press = st.button("Click here to initiate with AI", type = "primary")

if press: 
    if not images:
        st.error("You need to upload atleast one image.")
    elif not selected_option:
        st.error("You need to select difficulty level.")


    if images and selected_option:
        #note
        with st.container(border= True):
            st.subheader("Your note", anchor = False)

            # note spinner

            with st.spinner("AI is generating notes for you."): 
                generated_notes = note_generator(pil_image)

                #markdown clearnece
                generated_notes = generated_notes.replace("#", "")
                generated_notes = generated_notes.replace("*", "")
                generated_notes = generated_notes.replace("/", "")
                generated_notes = generated_notes.replace("-", "")
                generated_notes = generated_notes.replace("_", "")

                st.markdown(generated_notes) 
      
        #audio 
        with st.container(border= True):
            st.subheader("Audio Transcription")
            
            #audio spinner
            with st.spinner("AI is generating notes for you."): 
                audio_transcript = audio_transcription (generated_notes)
                st.audio(audio_transcript)


            
        #quiz
        with st.container(border= True):
            st.subheader(f"Quiz {selected_option} difficulty")

            with st.spinner("AI is generating notes for you."): 
                quizess = quiz_generator(pil_image, selected_option)
                st.markdown(quizess) ## It will be replaced by Gemini API result.

            
            



        