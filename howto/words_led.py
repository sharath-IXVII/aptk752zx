"""The film "How an LED makes light" (led) in Hindi, Telugu and Kannada. word|tag = picture event (tags are the English words), *word = marked, [excited] = how it is said."""
WORDS = {
"hi": {
 "come": "[excited] आओ, आज बिना गरम तार|wire के *रोशनी|light बनाते हैं!",
 "start": "एक *बैटरी|battery लो और एक *लैंप।|lamp इसके अंदर|inside एक पतला तार|wire *सफ़ेद|white गरम होकर *चमकता|glows है।",
 "hot": "पर इसमें कितनी *बर्बादी|wastes है! दस में से *नौ|nine हिस्से सिर्फ़ *गर्मी|heat बन जाते हैं।",
 "sil": "तो दो *क्रिस्टल|crystals लो। इसमें *इलेक्ट्रॉन|electrons ज़्यादा हैं। और उसमें हैं *होल,|holes यानी इलेक्ट्रॉन के लिए खाली सीटें।",
 "fall": "दोनों को *जोड़ो|join और *बैटरी|battery लगाओ। एक इलेक्ट्रॉन|electron होल में *गिरता|falls है। और हर|each बार, वो *रोशनी|light की एक चमक|flash फेंकता है!",
 "led": "ऊपर एक छोटा सा *गुंबद,|dome और नीचे दो *टाँगें।|legs यही है *एलईडी!|led",
 "colour": "और *रंग?|colour थोड़ा|small गिरे, तो *लाल।|red ज़्यादा|bigger गिरे, तो *हरा।|green सबसे ज़्यादा|biggest गिरे, तो *नीला!|blue",
 "white": "और *सफ़ेद?|white नीली|blue रोशनी, जो *पीले|yellow पाउडर|powder से होकर आए। यही है तुम्हारे कमरे का *लैंप!|lamp",
 "end": "और याद है, हमने शुरुआत किससे की थी?",
 "end2": "बस एक *बैटरी|battery और एक *लैंप|lamp से!"},
"te": {
 "come": "[excited] రండి, ఈరోజు వేడి తీగ|wire లేకుండా *వెలుతురు|light తయారు చేద్దాం!",
 "start": "ఒక *బ్యాటరీ,|battery ఒక *ల్యాంప్|lamp తీసుకోండి. లోపల|inside ఒక సన్నని తీగ|wire *తెల్లగా|white కాలి, *వెలుగుతుంది.|glows",
 "hot": "కానీ ఎంత *వృథా!|wastes పదిలో *తొమ్మిది|nine భాగాలు కేవలం *వేడి|heat మాత్రమే.",
 "sil": "అందుకే రెండు *క్రిస్టల్స్|crystals తీసుకోండి. దీనిలో *ఎలక్ట్రాన్లు|electrons ఎక్కువ. దానిలో *హోల్స్|holes ఉన్నాయి, అంటే ఎలక్ట్రాన్ల కోసం ఖాళీ సీట్లు.",
 "fall": "రెండిటినీ *కలిపి,|join ఒక *బ్యాటరీ|battery పెట్టండి. ఒక ఎలక్ట్రాన్|electron హోల్‌లో *పడుతుంది.|falls పడిన ప్రతిసారీ,|each ఒక *వెలుగు|light మెరుపు|flash వస్తుంది!",
 "led": "పైన ఒక చిన్న *గుమ్మటం,|dome కింద రెండు *కాళ్లు.|legs ఇదే *ఎల్ఈడీ!|led",
 "colour": "మరి *రంగు?|colour కొంచెం|small ఎత్తు నుంచి పడితే *ఎరుపు.|red ఇంకా|bigger ఎత్తు నుంచి పడితే *ఆకుపచ్చ.|green అన్నిటికంటే|biggest ఎత్తు నుంచి పడితే *నీలం!|blue",
 "white": "మరి *తెలుపు?|white నీలం|blue వెలుతురు, *పసుపు|yellow పొడి|powder గుండా వస్తే తెలుపు. ఇదే మీ గదిలోని *ల్యాంప్!|lamp",
 "end": "మరి మనం దేనితో మొదలుపెట్టాం?",
 "end2": "ఒక *బ్యాటరీ,|battery ఒక *ల్యాంప్‌తో!|lamp"},
"kn": {
 "come": "[excited] ಬನ್ನಿ, ಇವತ್ತು ಬಿಸಿ ತಂತಿ|wire ಇಲ್ಲದೆ *ಬೆಳಕು|light ಮಾಡೋಣ!",
 "start": "ಒಂದು *ಬ್ಯಾಟರಿ,|battery ಒಂದು *ಲ್ಯಾಂಪ್|lamp ತಗೊಳ್ಳಿ. ಒಳಗೆ|inside ಒಂದು ತೆಳ್ಳಗಿನ ತಂತಿ|wire *ಬೆಳ್ಳಗೆ|white ಕಾದು, *ಹೊಳೆಯುತ್ತೆ.|glows",
 "hot": "ಆದರೆ ಎಷ್ಟೊಂದು *ವ್ಯರ್ಥ!|wastes ಹತ್ತರಲ್ಲಿ *ಒಂಬತ್ತು|nine ಭಾಗ ಬರೀ *ಬಿಸಿಯಾಗಿ|heat ಹೋಗುತ್ತೆ.",
 "sil": "ಹಾಗಾಗಿ ಎರಡು *ಕ್ರಿಸ್ಟಲ್|crystals ತಗೊಳ್ಳಿ. ಇದರಲ್ಲಿ *ಎಲೆಕ್ಟ್ರಾನ್‌ಗಳು|electrons ಜಾಸ್ತಿ. ಅದರಲ್ಲಿ *ಹೋಲ್‌ಗಳಿವೆ,|holes ಅಂದರೆ ಎಲೆಕ್ಟ್ರಾನ್‌ಗಳಿಗೆ ಖಾಲಿ ಸೀಟುಗಳು.",
 "fall": "ಎರಡನ್ನೂ *ಜೋಡಿಸಿ,|join ಒಂದು *ಬ್ಯಾಟರಿ|battery ಹಾಕಿ. ಒಂದು ಎಲೆಕ್ಟ್ರಾನ್|electron ಹೋಲ್‌ಗೆ *ಬೀಳುತ್ತೆ.|falls ಬಿದ್ದ ಪ್ರತಿ|each ಸಲ, ಒಂದು *ಬೆಳಕಿನ|light ಮಿಂಚು|flash ಬರುತ್ತೆ!",
 "led": "ಮೇಲೆ ಒಂದು ಚಿಕ್ಕ *ಗುಮ್ಮಟ,|dome ಕೆಳಗೆ ಎರಡು *ಕಾಲು.|legs ಇದೇ *ಎಲ್ಇಡಿ!|led",
 "colour": "ಹಾಗಾದರೆ *ಬಣ್ಣ?|colour ಸ್ವಲ್ಪ|small ಎತ್ತರದಿಂದ ಬಿದ್ದರೆ *ಕೆಂಪು.|red ಇನ್ನೂ|bigger ಎತ್ತರದಿಂದ ಬಿದ್ದರೆ *ಹಸಿರು.|green ಎಲ್ಲಕ್ಕಿಂತ|biggest ಎತ್ತರದಿಂದ ಬಿದ್ದರೆ *ನೀಲಿ!|blue",
 "white": "ಮತ್ತೆ *ಬಿಳಿ?|white ನೀಲಿ|blue ಬೆಳಕು, *ಹಳದಿ|yellow ಪುಡಿಯ|powder ಮೂಲಕ ಬಂದರೆ ಬಿಳಿ. ಇದೇ ನಿಮ್ಮ ಕೋಣೆಯ *ಲ್ಯಾಂಪ್!|lamp",
 "end": "ನೆನಪಿದೆಯಾ, ನಾವು ಯಾವುದರಿಂದ ಶುರು ಮಾಡಿದೆವು?",
 "end2": "ಒಂದು *ಬ್ಯಾಟರಿ,|battery ಒಂದು *ಲ್ಯಾಂಪ್‌ನಿಂದ!|lamp"},
}

# title and text for the posts
META = {
"en": ("How does an LED make light?", "No hot wire: an electron falls into a hole and throws out a flash of light. How far it falls decides the colour.", "#electronics #led #semiconductor #physics #shorts"),
"hi": ("एलईडी रोशनी कैसे बनाती है?", "कोई गरम तार नहीं: इलेक्ट्रॉन एक होल में गिरता है और रोशनी फेंकता है। कितना गिरता है, उसी से रंग बनता है।", "#electronics #hindi #led #semiconductor #physics"),
"te": ("ఎల్ఈడీ వెలుతురు ఎలా ఇస్తుంది?", "వేడి తీగ లేదు: ఎలక్ట్రాన్ ఒక హోల్‌లో పడి వెలుగు మెరుపు ఇస్తుంది. ఎంత ఎత్తు నుంచి పడుతుందో దాన్ని బట్టి రంగు.", "#electronics #telugu #led #semiconductor #physics"),
"kn": ("ಎಲ್ಇಡಿ ಬೆಳಕು ಹೇಗೆ ಕೊಡುತ್ತೆ?", "ಬಿಸಿ ತಂತಿ ಇಲ್ಲ: ಎಲೆಕ್ಟ್ರಾನ್ ಒಂದು ಹೋಲ್‌ಗೆ ಬಿದ್ದು ಬೆಳಕಿನ ಮಿಂಚು ಕೊಡುತ್ತೆ. ಎಷ್ಟು ಎತ್ತರದಿಂದ ಬೀಳುತ್ತೆ ಅನ್ನೋದರಿಂದ ಬಣ್ಣ.", "#electronics #kannada #led #semiconductor #physics"),
}
