# Bangla AI TTS Studio

বাংলা লেখা থেকে MP3 বানানোর ওয়েব অ্যাপ। ভয়েস তৈরির জন্য ElevenLabs API ব্যবহার করে।

## গুরুত্বপূর্ণ
এই ZIP-এ অ্যাপের সম্পূর্ণ সোর্স কোড আছে। এটি নিজে থেকে অনলাইনে চালু হয় না। চালাতে Python পরিবেশ/হোস্টিং এবং আপনার নিজের ElevenLabs API Key প্রয়োজন। ChatGPT-এর নিজস্ব কোনো ব্যক্তিগত API Key এই অ্যাপে ব্যবহার করা যাবে না।

## Windows-এ চালানো
1. ZIP Extract করুন এবং এই ফোল্ডারে Command Prompt খুলুন।
2. Python 3.10+ ইনস্টল করুন।
3. চালান:
   `python -m venv .venv`
   `.venv\Scripts\activate`
   `pip install -r requirements.txt`
4. `.env.example` কপি করে `.env` নাম দিন।
5. `.env` ফাইলে `PASTE_KEY_HERE`-এর জায়গায় নিজের ElevenLabs API Key বসান।
6. চালান: `python app.py`
7. ব্রাউজারে খুলুন: `http://127.0.0.1:5000`

## Android ফোন
Android-এ Termux দিয়ে Python চালানো সম্ভব, তবে সেটআপ কিছুটা জটিল। সহজে সবসময় অনলাইনে চালাতে Render/Railway-এর মতো hosting service ব্যবহার করা যায়। সেখানে এই ZIP-এর ফাইলগুলো deploy করে `ELEVENLABS_API_KEY`-কে secret environment variable হিসেবে যোগ করতে হবে।

## নিরাপত্তা
- API Key কখনো কাউকে পাঠাবেন না।
- API Key HTML/JavaScript-এ বসাবেন না।
- `.env` ফাইল GitHub-এ আপলোড করবেন না।
- অপ্রত্যাশিত খরচ এড়াতে ElevenLabs account usage/limits দেখুন।

## বর্তমান ফিচার
- বাংলা টেক্সট ইনপুট
- ElevenLabs account-এর Voice list লোড
- Voice ID দিয়ে নির্দিষ্ট কণ্ঠ নির্বাচন
- MP3 তৈরি, প্লে ও ডাউনলোড
- API Key সার্ভার-সাইডে রাখা


## ইনস্টলযোগ্য Android অ্যাপ (PWA)
এই প্রজেক্টে PWA manifest, service worker এবং app icons যোগ করা হয়েছে। HTTPS-এ deploy করার পর Chrome Android-এ সাইট খুলে menu → **Install app** / **Add to Home screen** চাপলে অ্যাপের মতো ইনস্টল হবে। এটি Play Store APK নয়; ওয়েব অ্যাপের ইনস্টলযোগ্য সংস্করণ।

## Render-এ হোস্টিংয়ের সংক্ষিপ্ত ধাপ
1. ZIP Extract করে ফাইলগুলো নিজের GitHub repository-তে upload করুন।
2. Render-এ New → Web Service থেকে repository নির্বাচন করুন।
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`
5. Environment Variables-এ `ELEVENLABS_API_KEY` নামে নিজের API Key দিন (Secret হিসেবে)।
6. Deploy হলে Render-এর HTTPS URL খুলে Android Chrome থেকে Install app করুন।

API Key ছাড়া অ্যাপের UI চলবে, কিন্তু ভয়েস জেনারেশন হবে না। Deploy ও API পরীক্ষা সম্পন্ন হয়েছে বলে এই প্যাকেজ দাবি করছে না।
