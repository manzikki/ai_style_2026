A demo application that uses a Gemini AI API key,
takes picture of the user, allows to change his/her style.

How to run (locally):
pip install -r requirements.txt
export GEMINI_API_KEY=<your api key>
python app.py

If you want to connect over network, modify the app.run line like:
app.run(debug=True, host='0.0.0.0', port=port, ssl_context="adhoc")

