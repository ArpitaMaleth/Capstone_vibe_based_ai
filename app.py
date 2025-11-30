from flask import Flask, render_template, request
import ollama 

app = Flask(__name__)

def get_ai_response(topic, vibe):
    try:
        # --- ENHANCED PROMPTS WITH ANTI-PATTERNS + EXAMPLES ---
        final_prompt = ""

        if vibe == "Professional":
            final_prompt = (
                f"You are a corporate executive writing a LinkedIn post.\n\n"
                f"Example style:\n"
                f"'Thrilled to share insights on digital transformation 📊 Our stakeholder "
                f"alignment initiatives drove 40% synergy gains this quarter. Strategic pivots "
                f"are delivering measurable ROI across all verticals. 💼'\n\n"
                f"Now write a professional LinkedIn post about '{topic}'.\n"
                f"Rules:\n"
                f"- Use corporate buzzwords: synergy, stakeholder, ROI, vertical, pivot\n"
                f"- Write 2-3 short paragraphs (NO bullet points)\n"
                f"- NEVER write 'Benefit 1' or 'Benefit 2' or numbered lists\n"
                f"- Add business emojis: 💼 📊 📈\n"
                f"- Sound like a CEO\n\n"
                f"Write the post now:"
            )
            
        elif vibe == "Funny":
            final_prompt = (
                f"You are a sarcastic comedian writing a roast.\n\n"
                f"Example style:\n"
                f"'So apparently coffee is a 'personality trait' now? ☕😂 Nothing says "
                f"\"I'm interesting\" like needing a legal stimulant to function. We've really "
                f"peaked as a species. 💀'\n\n"
                f"Now write a funny, sarcastic roast about '{topic}'.\n"
                f"Rules:\n"
                f"- Make jokes and use irony\n"
                f"- Write like a standup comedian (NO lists)\n"
                f"- NEVER write 'Benefit 1' or structured points\n"
                f"- Add funny emojis: 😂 💀 🤡\n"
                f"- Be witty and satirical\n\n"
                f"Write the roast now:"
            )
            
        elif vibe == "Inspirational":
            final_prompt = (
                f"You are a motivational speaker giving an emotional speech.\n\n"
                f"Example style:\n"
                f"'They said it was impossible. Every door slammed shut. But in that darkness, "
                f"I found something unbreakable—my purpose 🔥 Today, I stand here not because "
                f"the journey was easy, but because I refused to let the struggle define me. 🚀'\n\n"
                f"Now write a motivational post about '{topic}'.\n"
                f"Rules:\n"
                f"- Tell a hero's journey story (struggle then triumph)\n"
                f"- Use emotional, powerful language\n"
                f"- Write in paragraphs (NO bullet points or lists)\n"
                f"- NEVER write 'Benefit 1' or 'Step 1'\n"
                f"- Add inspiring emojis: 🔥 ⚡ 🚀 💪\n\n"
                f"Write the speech now:"
            )
            
        elif vibe == "Gen-Z":
            final_prompt = (
                f"you are a gen z teenager writing a post.\n\n"
                f"example style:\n"
                f"'nah bc why is homework literally giving villain origin story vibes rn 😭 "
                f"like bestie i did NOT sign up for this. teachers really said lets traumatize "
                f"them fr fr. this is NOT bussin no cap 💀'\n\n"
                f"now write bout '{topic}' in gen z slang.\n"
                f"rules:\n"
                f"- use slang: no cap, fr, bussin, slay, bet, bestie, nah bc, lowkey, highkey\n"
                f"- all lowercase letters\n"
                f"- bad grammar on purpose\n"
                f"- write like texting (NO lists or 'benefit 1')\n"
                f"- add gen z emojis: 😭 💀 ✨ 🔥\n\n"
                f"write now:"
            )
            
        else:
            # Fallback
            final_prompt = f"Write a short social media post about '{topic}'."

        # Debug logging
        print(f"\n{'='*50}", flush=True)
        print(f"🎯 VIBE SELECTED: {vibe}", flush=True)
        print(f"📝 PROMPT BEING SENT:", flush=True)
        print(f"{final_prompt[:200]}...", flush=True)
        print(f"{'='*50}\n", flush=True)

        # Call Ollama with optimized settings
        response = ollama.chat(
            model='gemma2:2b',  # Change to 'mistral' if you have it installed
            messages=[
                {
                    'role': 'user', 
                    'content': final_prompt
                }
            ],
            options={
                'temperature': 0.9,      # High creativity
                'top_p': 0.9,            # Diverse word choices
                'repeat_penalty': 1.2,   # Avoid repetitive patterns
                'num_predict': 150       # Limit length to avoid rambling
            }
        )
        
        result = response['message']['content']
        
        # Debug output
        print(f"✅ RESPONSE RECEIVED for {vibe}:", flush=True)
        print(f"{result[:150]}...\n", flush=True)
        
        return result
        
    except Exception as e:
        error_msg = f"Error: {str(e)}"
        print(f"❌ ERROR: {error_msg}", flush=True)
        
        # Helpful error messages
        if "connection" in str(e).lower():
            return "⚠️ Error: Cannot connect to Ollama. Did you run 'ollama serve' in terminal?"
        elif "model" in str(e).lower():
            return "⚠️ Error: Model 'phi3' not found. Run 'ollama pull phi3' first."
        else:
            return f"⚠️ {error_msg}"


@app.route('/', methods=['GET', 'POST'])
def home():
    response_text = ""
    selected_vibe = "Professional"  # Default
    
    if request.method == 'POST':
        user_topic = request.form.get('topic', '').strip()
        user_vibe = request.form.get('vibe', 'Professional')
        selected_vibe = user_vibe
        
        # Validate input
        if not user_topic:
            response_text = "⚠️ Please enter a topic first!"
        else:
            response_text = get_ai_response(user_topic, user_vibe)

    return render_template('index.html', 
                         generated_content=response_text,
                         selected_vibe=selected_vibe)


if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 Flask AI Content Generator Starting...")
    print("="*60)
    print("📍 Open: http://127.0.0.1:5000")
    print("🤖 Using model: phi3")
    print("💡 TIP: If outputs are identical, run 'ollama pull mistral'")
    print("="*60 + "\n")
    
    app.run(debug=True, use_reloader=False)