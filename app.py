"""
FLASH LEARNING - COMPLETE FLASK APP
Updated with EDIT PROFILE FIX
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import json
import random
import os
from datetime import datetime
import sqlite3
from functools import wraps

# ==================== APP INITIALIZATION ====================
app = Flask(__name__)
app.secret_key = 'flash_learning_secret_key_2025_ai_quiz_generator'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///flash_learning.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)

# ==================== DATABASE MODELS ====================
class User(db.Model):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    class_name = db.Column(db.String(50), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    total_quizzes = db.Column(db.Integer, default=0)
    total_score = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Quiz(db.Model):
    __tablename__ = 'quiz'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    topic = db.Column(db.String(200), nullable=False)
    language = db.Column(db.String(20), nullable=False)
    score = db.Column(db.Integer, default=0)
    total_questions = db.Column(db.Integer, default=0)
    percentage = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Create tables
with app.app_context():
    try:
        db.create_all()
        print("✅ Database tables created successfully!")
    except Exception as e:
        print(f"⚠️ Database error: {e}")

# ==================== ULTIMATE AI GENERATOR ====================
class UltimateAIGenerator:
    """Ultimate AI quiz generator with 15 unique questions for each topic"""
    
    def __init__(self):
        # Question banks for each topic
        self.topics_database = {
            'computer': {
                'english': {
                    'questions': [
                        "What does CPU stand for?",
                        "Which programming language is known as the 'mother of all languages'?",
                        "What is the purpose of RAM in a computer?",
                        "Who is known as the father of computer science?",
                        "What does HTML stand for?",
                        "Which company developed the Windows operating system?",
                        "What is the binary equivalent of decimal number 15?",
                        "What does URL stand for?",
                        "Which data structure uses FIFO principle?",
                        "What is the time complexity of binary search?",
                        "What does SQL stand for?",
                        "Which protocol is used for secure web browsing?",
                        "What is the purpose of a firewall?",
                        "What does API stand for?",
                        "Which language is used for styling web pages?"
                    ],
                    'answers': [
                        ["Central Processing Unit", "Computer Processing Unit", "Central Process Unit", "Computer Process Unit"],
                        ["C", "Python", "Java", "Assembly"],
                        ["Temporary storage for running programs", "Permanent storage for files", "Processing calculations", "Display graphics"],
                        ["Alan Turing", "Bill Gates", "Steve Jobs", "Charles Babbage"],
                        ["HyperText Markup Language", "HighText Machine Language", "HyperText Machine Language", "HighText Markup Language"],
                        ["Microsoft", "Apple", "Google", "IBM"],
                        ["1111", "1010", "1100", "1001"],
                        ["Uniform Resource Locator", "Universal Resource Link", "Uniform Resource Link", "Universal Resource Locator"],
                        ["Queue", "Stack", "Array", "Linked List"],
                        ["O(log n)", "O(n)", "O(n²)", "O(1)"],
                        ["Structured Query Language", "Simple Query Language", "Structured Question Language", "Simple Question Language"],
                        ["HTTPS", "HTTP", "FTP", "TCP"],
                        ["Network security system", "Internet speed booster", "Virus scanner", "Data backup tool"],
                        ["Application Programming Interface", "Application Program Interface", "Advanced Programming Interface", "Advanced Program Interface"],
                        ["CSS", "HTML", "JavaScript", "Python"]
                    ],
                    'correct': ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A"]
                },
                'hindi': {
                    'questions': [
                        "CPU का फुल फॉर्म क्या है?",
                        "किस प्रोग्रामिंग भाषा को 'सभी भाषाओं की जननी' कहा जाता है?",
                        "कंप्यूटर में RAM का क्या उद्देश्य है?",
                        "कम्प्यूटर विज्ञान के जनक कौन हैं?",
                        "HTML का फुल फॉर्म क्या है?",
                        "विंडोज ऑपरेटिंग सिस्टम किस कंपनी ने बनाया?",
                        "दशमलव संख्या 15 का बाइनरी समकक्ष क्या है?",
                        "URL का फुल फॉर्म क्या है?",
                        "कौन सी डेटा संरचना FIFO सिद्धांत का उपयोग करती है?",
                        "बाइनरी सर्च की टाइम कॉम्प्लेक्सिटी क्या है?",
                        "SQL का फुल फॉर्म क्या है?",
                        "सुरक्षित वेब ब्राउजिंग के लिए किस प्रोटोकॉल का उपयोग किया जाता है?",
                        "फायरवॉल का क्या उद्देश्य है?",
                        "API का फुल फॉर्म क्या है?",
                        "वेब पेजों को स्टाइल करने के लिए किस भाषा का उपयोग किया जाता है?"
                    ],
                    'answers': [
                        ["सेंट्रल प्रोसेसिंग यूनिट", "कंप्यूटर प्रोसेसिंग यूनिट", "सेंट्रल प्रोसेस यूनिट", "कंप्यूटर प्रोसेस यूनिट"],
                        ["C", "Python", "Java", "Assembly"],
                        ["चल रहे प्रोग्रामों के लिए अस्थायी संग्रहण", "फाइलों के लिए स्थायी संग्रहण", "गणना प्रसंस्करण", "ग्राफिक्स प्रदर्शित करना"],
                        ["एलन ट्यूरिंग", "बिल गेट्स", "स्टीव जॉब्स", "चार्ल्स बैबेज"],
                        ["हाइपरटेक्स्ट मार्कअप लैंग्वेज", "हाईटेक्स्ट मशीन लैंग्वेज", "हाइपरटेक्स्ट मशीन लैंग्वेज", "हाईटेक्स्ट मार्कअप लैंग्वेज"],
                        ["माइक्रोसॉफ्ट", "एप्पल", "गूगल", "IBM"],
                        ["1111", "1010", "1100", "1001"],
                        ["यूनिफॉर्म रिसोर्स लोकेटर", "यूनिवर्सल रिसोर्स लिंक", "यूनिफॉर्म रिसोर्स लिंक", "यूनिवर्सल रिसोर्स लोकेटर"],
                        ["क्यू", "स्टैक", "एरे", "लिंक्ड लिस्ट"],
                        ["O(log n)", "O(n)", "O(n²)", "O(1)"],
                        ["स्ट्रक्चर्ड क्वेरी लैंग्वेज", "सिंपल क्वेरी लैंग्वेज", "स्ट्रक्चर्ड क्वेश्चन लैंग्वेज", "सिंपल क्वेश्चन लैंग्वेज"],
                        ["HTTPS", "HTTP", "FTP", "TCP"],
                        ["नेटवर्क सुरक्षा प्रणाली", "इंटरनेट स्पीड बूस्टर", "वायरस स्कैनर", "डेटा बैकअप टूल"],
                        ["एप्लीकेशन प्रोग्रामिंग इंटरफेस", "एप्लीकेशन प्रोग्राम इंटरफेस", "एडवांस्ड प्रोग्रामिंग इंटरफेस", "एडवांस्ड प्रोग्राम इंटरफेस"],
                        ["CSS", "HTML", "JavaScript", "Python"]
                    ],
                    'correct': ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A"]
                }
            },
            'history': {
                'english': {
                    'questions': [
                        "When did India gain independence?",
                        "Who was the first Prime Minister of India?",
                        "The Mughal Empire was founded by whom?",
                        "When did World War II end?",
                        "Who discovered America?",
                        "The French Revolution began in which year?",
                        "Who was known as the 'Iron Man of India'?",
                        "When did the Titanic sink?",
                        "Who built the Taj Mahal?",
                        "The Berlin Wall fell in which year?",
                        "Who was the first woman Prime Minister of India?",
                        "The Renaissance began in which country?",
                        "Who wrote the Indian Constitution?",
                        "When did the Cold War end?",
                        "Who was the first President of the United States?"
                    ],
                    'answers': [
                        ["1947", "1950", "1945", "1942"],
                        ["Jawaharlal Nehru", "Mahatma Gandhi", "Sardar Patel", "Rajendra Prasad"],
                        ["Babur", "Akbar", "Aurangzeb", "Shah Jahan"],
                        ["1945", "1944", "1946", "1943"],
                        ["Christopher Columbus", "Vasco da Gama", "Amerigo Vespucci", "Marco Polo"],
                        ["1789", "1776", "1799", "1804"],
                        ["Sardar Vallabhbhai Patel", "Subhash Chandra Bose", "Bhagat Singh", "Chandrashekhar Azad"],
                        ["1912", "1905", "1920", "1915"],
                        ["Shah Jahan", "Akbar", "Aurangzeb", "Jahangir"],
                        ["1989", "1991", "1985", "1995"],
                        ["Indira Gandhi", "Margaret Thatcher", "Benazir Bhutto", "Golda Meir"],
                        ["Italy", "France", "England", "Germany"],
                        ["Dr. B.R. Ambedkar", "Mahatma Gandhi", "Jawaharlal Nehru", "Rajendra Prasad"],
                        ["1991", "1989", "1995", "2000"],
                        ["George Washington", "Thomas Jefferson", "Abraham Lincoln", "John Adams"]
                    ],
                    'correct': ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A"]
                },
                'hindi': {
                    'questions': [
                        "भारत को कब आजादी मिली?",
                        "भारत के पहले प्रधानमंत्री कौन थे?",
                        "मुगल साम्राज्य की स्थापना किसने की?",
                        "द्वितीय विश्व युद्ध कब समाप्त हुआ?",
                        "अमेरिका की खोज किसने की?",
                        "फ्रांसीसी क्रांति किस वर्ष शुरू हुई?",
                        "'भारत के लौह पुरुष' के रूप में किसे जाना जाता है?",
                        "टाइटैनिक कब डूबा?",
                        "ताजमहल किसने बनवाया?",
                        "बर्लिन की दीवार किस वर्ष गिरी?",
                        "भारत की पहली महिला प्रधानमंत्री कौन थीं?",
                        "पुनर्जागरण किस देश में शुरू हुआ?",
                        "भारतीय संविधान किसने लिखा?",
                        "शीत युद्ध कब समाप्त हुआ?",
                        "अमेरिका के पहले राष्ट्रपति कौन थे?"
                    ],
                    'answers': [
                        ["1947", "1950", "1945", "1942"],
                        ["जवाहरलाल नेहरू", "महात्मा गांधी", "सरदार पटेल", "राजेंद्र प्रसाद"],
                        ["बाबर", "अकबर", "औरंगजेब", "शाहजहाँ"],
                        ["1945", "1944", "1946", "1943"],
                        ["क्रिस्टोफर कोलंबस", "वास्को डी गामा", "अमेरिगो वेस्पुची", "मार्को पोलो"],
                        ["1789", "1776", "1799", "1804"],
                        ["सरदार वल्लभभाई पटेल", "सुभाष चंद्र बोस", "भगत सिंह", "चंद्रशेखर आजाद"],
                        ["1912", "1905", "1920", "1915"],
                        ["शाहजहाँ", "अकबर", "औरंगजेब", "जहाँगीर"],
                        ["1989", "1991", "1985", "1995"],
                        ["इंदिरा गांधी", "मार्गरेट थैचर", "बेनजीर भुट्टो", "गोल्डा मेयर"],
                        ["इटली", "फ्रांस", "इंग्लैंड", "जर्मनी"],
                        ["डॉ. बी.आर. अंबेडकर", "महात्मा गांधी", "जवाहरलाल नेहरू", "राजेंद्र प्रसाद"],
                        ["1991", "1989", "1995", "2000"],
                        ["जॉर्ज वाशिंगटन", "थॉमस जेफरसन", "अब्राहम लिंकन", "जॉन एडम्स"]
                    ],
                    'correct': ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A"]
                }
            },
            'science': {
                'english': {
                    'questions': [
                        "What is the chemical symbol for water?",
                        "Which planet is known as the Red Planet?",
                        "What is the process by which plants make food?",
                        "Which gas do plants absorb from the atmosphere?",
                        "What is the hardest natural substance on Earth?",
                        "What is the boiling point of water in Celsius?",
                        "Which part of the plant conducts photosynthesis?",
                        "What is the study of living organisms called?",
                        "Which gas is most abundant in Earth's atmosphere?",
                        "What is the speed of light?",
                        "What does DNA stand for?",
                        "Which scientist discovered gravity?",
                        "What is the unit of electric current?",
                        "Which metal is liquid at room temperature?",
                        "What is the chemical formula of table salt?"
                    ],
                    'answers': [
                        ["H₂O", "CO₂", "O₂", "N₂"],
                        ["Mars", "Venus", "Jupiter", "Saturn"],
                        ["Photosynthesis", "Respiration", "Digestion", "Transpiration"],
                        ["Carbon dioxide", "Oxygen", "Nitrogen", "Hydrogen"],
                        ["Diamond", "Gold", "Iron", "Platinum"],
                        ["100°C", "0°C", "50°C", "150°C"],
                        ["Leaves", "Roots", "Stem", "Flowers"],
                        ["Biology", "Chemistry", "Physics", "Geology"],
                        ["Nitrogen", "Oxygen", "Carbon dioxide", "Argon"],
                        ["299,792 km/s", "150,000 km/s", "450,000 km/s", "100,000 km/s"],
                        ["Deoxyribonucleic Acid", "Dynamic Nuclear Acid", "Deoxy Nuclear Acid", "Dynamic Nucleic Acid"],
                        ["Isaac Newton", "Albert Einstein", "Galileo Galilei", "Nikola Tesla"],
                        ["Ampere", "Volt", "Watt", "Ohm"],
                        ["Mercury", "Gold", "Silver", "Copper"],
                        ["NaCl", "H₂O", "CO₂", "HCl"]
                    ],
                    'correct': ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A"]
                },
                'hindi': {
                    'questions': [
                        "पानी का रासायनिक प्रतीक क्या है?",
                        "किस ग्रह को लाल ग्रह कहा जाता है?",
                        "पौधे भोजन बनाने की किस प्रक्रिया का उपयोग करते हैं?",
                        "पौधे वातावरण से कौन सी गैस अवशोषित करते हैं?",
                        "पृथ्वी पर सबसे कठोर प्राकृतिक पदार्थ क्या है?",
                        "पानी का क्वथनांक सेल्सियस में कितना होता है?",
                        "पौधे का कौन सा भाग प्रकाश संश्लेषण करता है?",
                        "जीवित जीवों के अध्ययन को क्या कहा जाता है?",
                        "पृथ्वी के वायुमंडल में कौन सी गैस सबसे अधिक मात्रा में है?",
                        "प्रकाश की गति क्या है?",
                        "DNA का फुल फॉर्म क्या है?",
                        "गुरुत्वाकर्षण की खोज किस वैज्ञानिक ने की?",
                        "विद्युत धारा की इकाई क्या है?",
                        "कौन सी धातु कमरे के तापमान पर तरल होती है?",
                        "टेबल सॉल्ट का रासायनिक सूत्र क्या है?"
                    ],
                    'answers': [
                        ["H₂O", "CO₂", "O₂", "N₂"],
                        ["मंगल", "शुक्र", "बृहस्पति", "शनि"],
                        ["प्रकाश संश्लेषण", "श्वसन", "पाचन", "वाष्पोत्सर्जन"],
                        ["कार्बन डाइऑक्साइड", "ऑक्सीजन", "नाइट्रोजन", "हाइड्रोजन"],
                        ["हीरा", "सोना", "लोहा", "प्लैटिनम"],
                        ["100°C", "0°C", "50°C", "150°C"],
                        ["पत्तियाँ", "जड़ें", "तना", "फूल"],
                        ["जीव विज्ञान", "रसायन विज्ञान", "भौतिक विज्ञान", "भूविज्ञान"],
                        ["नाइट्रोजन", "ऑक्सीजन", "कार्बन डाइऑक्साइड", "आर्गन"],
                        ["299,792 किमी/से", "150,000 किमी/से", "450,000 किमी/से", "100,000 किमी/से"],
                        ["डीऑक्सीराइबोन्यूक्लिक एसिड", "डायनामिक न्यूक्लियर एसिड", "डीऑक्सी न्यूक्लियर एसिड", "डायनामिक न्यूक्लिक एसिड"],
                        ["आइजैक न्यूटन", "अल्बर्ट आइंस्टीन", "गैलीलियो गैलिली", "निकोला टेस्ला"],
                        ["एम्पीयर", "वोल्ट", "वाट", "ओम"],
                        ["पारा", "सोना", "चाँदी", "ताँबा"],
                        ["NaCl", "H₂O", "CO₂", "HCl"]
                    ],
                    'correct': ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A"]
                }
            },
            'math': {
                'english': {
                    'questions': [
                        "What is 15 × 15?",
                        "How many degrees are in a right angle?",
                        "What is the value of π (pi) approximately?",
                        "What is the square root of 144?",
                        "How many sides does a hexagon have?",
                        "What is 25% of 200?",
                        "What is the area of a square with side 5 cm?",
                        "What is 2³ (2 cubed)?",
                        "How many centimeters are in a meter?",
                        "What is the sum of angles in a triangle?",
                        "What is 0.5 as a fraction?",
                        "What is the next prime number after 7?",
                        "What is 3/4 as a decimal?",
                        "What is the perimeter of a rectangle with length 10 and width 5?",
                        "What is 1000 ÷ 100?"
                    ],
                    'answers': [
                        ["225", "250", "200", "275"],
                        ["90°", "180°", "45°", "360°"],
                        ["3.14", "2.71", "1.61", "4.14"],
                        ["12", "11", "13", "14"],
                        ["6", "5", "7", "8"],
                        ["50", "25", "75", "100"],
                        ["25 cm²", "20 cm²", "30 cm²", "15 cm²"],
                        ["8", "6", "4", "16"],
                        ["100", "10", "1000", "10000"],
                        ["180°", "90°", "360°", "270°"],
                        ["1/2", "1/4", "2/1", "5/10"],
                        ["11", "8", "9", "10"],
                        ["0.75", "0.25", "0.5", "0.3"],
                        ["30", "20", "15", "50"],
                        ["10", "1", "100", "10000"]
                    ],
                    'correct': ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A"]
                },
                'hindi': {
                    'questions': [
                        "15 × 15 क्या है?",
                        "समकोण में कितने डिग्री होते हैं?",
                        "π (पाई) का अनुमानित मूल्य क्या है?",
                        "144 का वर्गमूल क्या है?",
                        "षट्भुज में कितनी भुजाएँ होती हैं?",
                        "200 का 25% क्या है?",
                        "5 सेमी भुजा वाले वर्ग का क्षेत्रफल क्या है?",
                        "2³ (2 घन) क्या है?",
                        "एक मीटर में कितने सेंटीमीटर होते हैं?",
                        "त्रिभुज में कोणों का योग क्या है?",
                        "0.5 को भिन्न के रूप में क्या कहते हैं?",
                        "7 के बाद अगली अभाज्य संख्या क्या है?",
                        "3/4 को दशमलव में क्या कहते हैं?",
                        "लंबाई 10 और चौड़ाई 5 वाले आयत का परिमाप क्या है?",
                        "1000 ÷ 100 क्या है?"
                    ],
                    'answers': [
                        ["225", "250", "200", "275"],
                        ["90°", "180°", "45°", "360°"],
                        ["3.14", "2.71", "1.61", "4.14"],
                        ["12", "11", "13", "14"],
                        ["6", "5", "7", "8"],
                        ["50", "25", "75", "100"],
                        ["25 सेमी²", "20 सेमी²", "30 सेमी²", "15 सेमी²"],
                        ["8", "6", "4", "16"],
                        ["100", "10", "1000", "10000"],
                        ["180°", "90°", "360°", "270°"],
                        ["1/2", "1/4", "2/1", "5/10"],
                        ["11", "8", "9", "10"],
                        ["0.75", "0.25", "0.5", "0.3"],
                        ["30", "20", "15", "50"],
                        ["10", "1", "100", "10000"]
                    ],
                    'correct': ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A"]
                }
            }
        }
    
    def generate_questions(self, topic, language='english', num_questions=15):
        """Generate 15 unique questions for the given topic"""
        print(f"🤖 Generating 15 questions for '{topic}' in {language}")
        
        # Normalize topic name
        topic_lower = topic.lower().strip()
        
        # Try to find exact match in database
        exact_match = None
        for db_topic in self.topics_database:
            if db_topic in topic_lower or topic_lower in db_topic:
                exact_match = db_topic
                break
        
        # If no match, use computer as default
        if not exact_match:
            exact_match = 'computer'
        
        print(f"✅ Using topic: {exact_match}")
        topic_data = self.topics_database.get(exact_match, self.topics_database['computer'])
        lang_data = topic_data.get(language, topic_data['english'])
        
        questions = []
        available_indices = list(range(len(lang_data['questions'])))
        
        # Randomly select 15 questions without repetition
        num_to_select = min(num_questions, len(available_indices))
        selected_indices = random.sample(available_indices, num_to_select)
        
        for idx in selected_indices:
            questions.append({
                'question': lang_data['questions'][idx],
                'options': lang_data['answers'][idx],
                'correct': lang_data['correct'][idx],
                'explanation': "This is the correct answer based on verified knowledge.",
                'type': 'mcq',
                'number': len(questions) + 1
            })
        
        return questions

# Create AI generator instance
ai_generator = UltimateAIGenerator()

# ==================== FLASK ROUTES ====================
@app.route('/')
def home():
    """Home page"""
    if 'user_id' in session:
        return redirect('/dashboard')
    return render_template('home.html')

@app.route('/signin', methods=['POST'])
def signin():
    """Sign in user"""
    try:
        # Get form data
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        class_name = request.form.get('class_name', '').strip()
        age_str = request.form.get('age', '').strip()
        
        # Validation
        if not first_name or not last_name or not class_name or not age_str:
            return jsonify({'success': False, 'error': 'All fields are required'})
        
        try:
            age = int(age_str)
            if age < 1 or age > 120:
                return jsonify({'success': False, 'error': 'Age must be between 1 and 120'})
        except ValueError:
            return jsonify({'success': False, 'error': 'Age must be a number'})
        
        print(f"📝 Signing in: {first_name} {last_name}, Class: {class_name}, Age: {age}")
        
        # Check if user exists
        user = User.query.filter_by(
            first_name=first_name,
            last_name=last_name,
            class_name=class_name,
            age=age
        ).first()
        
        # If user doesn't exist, create new
        if not user:
            user = User(
                first_name=first_name,
                last_name=last_name,
                class_name=class_name,
                age=age,
                total_quizzes=0,
                total_score=0
            )
            db.session.add(user)
            db.session.commit()
            print(f"✅ New user created: {user.id}")
        
        # Set session
        session['user_id'] = user.id
        session['first_name'] = user.first_name
        session['last_name'] = user.last_name
        session['class_name'] = user.class_name
        session['age'] = user.age
        
        return jsonify({
            'success': True,
            'user_name': f"{first_name} {last_name}",
            'redirect_url': '/dashboard'
        })
        
    except Exception as e:
        print(f"❌ Signin error: {e}")
        return jsonify({'success': False, 'error': f'Signin failed: {str(e)}'})

@app.route('/dashboard')
def dashboard():
    """User dashboard"""
    if 'user_id' not in session:
        return redirect('/')
    
    try:
        user_id = session['user_id']
        user_name = f"{session.get('first_name', '')} {session.get('last_name', '')}"
        
        # Get user stats
        user_quizzes = Quiz.query.filter_by(user_id=user_id).all()
        total_quizzes = len(user_quizzes)
        
        total_score = 0
        total_questions = 0
        percentages = []
        
        for quiz in user_quizzes:
            total_score += quiz.score
            total_questions += quiz.total_questions
            if quiz.percentage > 0:
                percentages.append(quiz.percentage)
        
        avg_score = sum(percentages) / len(percentages) if percentages else 0
        best_score = max(percentages) if percentages else 0
        
        # Get recent activities
        recent_activities = []
        for quiz in user_quizzes[-5:]:
            recent_activities.append({
                'topic': quiz.topic,
                'score': round(quiz.percentage, 1),
                'date': quiz.created_at.strftime('%b %d, %Y'),
                'details': f"{quiz.score}/{quiz.total_questions} correct"
            })
        
        return render_template('index.html',
                             user_name=user_name,
                             user_avg=round(avg_score, 1),
                             user_best=round(best_score, 1),
                             user_quizzes=total_quizzes,
                             total_questions=total_questions,
                             recent_activities=recent_activities)
                             
    except Exception as e:
        print(f"❌ Dashboard error: {e}")
        return redirect('/')

@app.route('/generate', methods=['POST'])
def generate_quiz():
    """Generate quiz using improved AI"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'error': 'Please sign in first'})
        
        data = request.json
        topic = data.get('topic', '').strip()
        language = data.get('language', 'english')
        
        if not topic:
            return jsonify({'success': False, 'error': 'Please enter a topic'})
        
        print(f"🎯 Generating quiz for: {topic} in {language}")
        
        # Generate 15 questions using AI generator
        questions = ai_generator.generate_questions(topic, language, 15)
        
        return jsonify({
            'success': True,
            'questions': questions,
            'topic': topic,
            'language': language,
            'total': len(questions)
        })
        
    except Exception as e:
        print(f"❌ Generate error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': f'Failed to generate quiz: {str(e)}'})

@app.route('/submit', methods=['POST'])
def submit_quiz():
    """Submit quiz answers"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'error': 'Please sign in first'})
        
        data = request.json
        user_answers = data.get('answers', {})
        questions = data.get('questions', [])
        topic = data.get('topic', 'Unknown')
        language = data.get('language', 'english')
        
        # Calculate score
        correct = 0
        total = len(questions)
        results = []
        
        for i, q in enumerate(questions):
            user_answer = user_answers.get(str(i))
            correct_answer = q.get('correct', 'A')
            is_correct = (user_answer == correct_answer)
            
            if is_correct:
                correct += 1
            
            results.append({
                'question': q.get('question', f'Question {i+1}'),
                'user_answer': user_answer or 'Not answered',
                'correct_answer': correct_answer,
                'is_correct': is_correct,
                'explanation': q.get('explanation', '')
            })
        
        score = correct
        percentage = (correct / total * 100) if total > 0 else 0
        
        # Save to database
        quiz = Quiz(
            user_id=session['user_id'],
            topic=topic,
            language=language,
            score=score,
            total_questions=total,
            percentage=percentage
        )
        db.session.add(quiz)
        
        # Update user stats
        user = User.query.get(session['user_id'])
        if user:
            user.total_quizzes = (user.total_quizzes or 0) + 1
            user.total_score = (user.total_score or 0) + score
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'score': score,
            'total': total,
            'percentage': round(percentage, 2),
            'results': results
        })
        
    except Exception as e:
        print(f"❌ Submit error: {e}")
        return jsonify({'success': False, 'error': 'Failed to submit quiz'})

@app.route('/get_user_stats')
def get_user_stats():
    """Get user statistics"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not signed in'})
    
    user_id = session['user_id']
    
    try:
        quizzes = Quiz.query.filter_by(user_id=user_id).all()
        
        total_quizzes = len(quizzes)
        total_questions = sum(q.total_questions for q in quizzes)
        
        percentages = [q.percentage for q in quizzes if q.percentage > 0]
        avg_score = sum(percentages) / len(percentages) if percentages else 0
        best_score = max(percentages) if percentages else 0
        
        return jsonify({
            'success': True,
            'total_quizzes': total_quizzes,
            'total_questions': total_questions,
            'average_score': round(avg_score, 1),
            'best_score': round(best_score, 1)
        })
        
    except Exception as e:
        print(f"❌ Stats error: {e}")
        return jsonify({
            'success': True,
            'total_quizzes': 0,
            'total_questions': 0,
            'average_score': 0,
            'best_score': 0
        })

@app.route('/get_recent_activity')
def get_recent_activity():
    """Get recent activity"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not signed in'})
    
    user_id = session['user_id']
    
    try:
        quizzes = Quiz.query.filter_by(user_id=user_id)\
            .order_by(Quiz.created_at.desc())\
            .limit(5).all()
        
        activities = []
        for quiz in quizzes:
            activities.append({
                'topic': quiz.topic,
                'score': round(quiz.percentage, 1),
                'date': quiz.created_at.strftime('%b %d, %Y'),
                'details': f"{quiz.score}/{quiz.total_questions} correct"
            })
        
        return jsonify({
            'success': True,
            'activities': activities
        })
        
    except Exception as e:
        print(f"❌ Activity error: {e}")
        return jsonify({
            'success': True,
            'activities': []
        })

@app.route('/edit_profile', methods=['POST'])
def edit_profile():
    """Edit user profile"""
    try:
        if 'user_id' not in session:
            return jsonify({'success': False, 'error': 'Not signed in'})
        
        data = request.json
        first_name = data.get('first_name', '').strip()
        last_name = data.get('last_name', '').strip()
        class_name = data.get('class_name', '').strip()
        age = data.get('age', 0)
        
        if not first_name or not last_name:
            return jsonify({'success': False, 'error': 'Name is required'})
        
        # Update session
        session['first_name'] = first_name
        session['last_name'] = last_name
        session['class_name'] = class_name
        session['age'] = age
        
        # Update database
        user = User.query.get(session['user_id'])
        if user:
            user.first_name = first_name
            user.last_name = last_name
            user.class_name = class_name
            user.age = age
            db.session.commit()
        
        return jsonify({
            'success': True,
            'user_name': f"{first_name} {last_name}"
        })
        
    except Exception as e:
        print(f"❌ Profile edit error: {e}")
        return jsonify({'success': False, 'error': str(e)})

@app.route('/get_profile_data')
def get_profile_data():
    """Get current user profile data"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Not signed in'})
    
    try:
        user = User.query.get(session['user_id'])
        if user:
            return jsonify({
                'success': True,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'class_name': user.class_name,
                'age': user.age,
                'full_name': f"{user.first_name} {user.last_name}"
            })
        else:
            return jsonify({'success': False, 'error': 'User not found'})
    except Exception as e:
        print(f"❌ Profile data error: {e}")
        return jsonify({'success': False, 'error': str(e)})

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect('/')

@app.route('/get_section_content/<section>')
def get_section_content(section):
    """Get section content dynamically"""
    try:
        if 'user_id' not in session:
            return "Please sign in first", 401
        
        if section == 'leaderboard':
            # Get all users with quizzes
            users = User.query.all()
            
            top_scores = []
            for user in users:
                user_quizzes = Quiz.query.filter_by(user_id=user.id).all()
                
                if user_quizzes:
                    total_score = sum(q.score for q in user_quizzes)
                    total_questions = sum(q.total_questions for q in user_quizzes)
                    percentages = [q.percentage for q in user_quizzes if q.percentage > 0]
                    
                    avg_score = sum(percentages) / len(percentages) if percentages else 0
                    best_score = max(percentages) if percentages else 0
                    
                    top_scores.append({
                        'first_name': user.first_name,
                        'last_name': user.last_name,
                        'class_name': user.class_name,
                        'total_quizzes': len(user_quizzes),
                        'avg_score': round(avg_score, 1),
                        'best_score': round(best_score, 1),
                        'user_id': user.id
                    })
            
            # Sort by best score
            top_scores.sort(key=lambda x: x['best_score'], reverse=True)
            
            # Get current user stats
            current_user_quizzes = Quiz.query.filter_by(user_id=session['user_id']).all()
            user_avg = 0
            user_best = 0
            user_quizzes_count = len(current_user_quizzes)
            
            if current_user_quizzes:
                percentages = [q.percentage for q in current_user_quizzes if q.percentage > 0]
                user_avg = sum(percentages) / len(percentages) if percentages else 0
                user_best = max(percentages) if percentages else 0
            
            return render_template('section_leaderboard.html',
                                 top_scores=top_scores[:10],
                                 session_user_id=session.get('user_id'),
                                 user_name=f"{session.get('first_name', '')} {session.get('last_name', '')}",
                                 user_avg=round(user_avg, 1),
                                 user_best=round(user_best, 1),
                                 user_quizzes=user_quizzes_count)
        
        elif section == 'about':
            return render_template('section_about.html')
        
        elif section == 'contact':
            return render_template('section_contact.html')
        
        elif section == 'services':
            return render_template('section_services.html')
        
        else:
            return "Section not found", 404
            
    except Exception as e:
        print(f"❌ Section error: {e}")
        return f"Error loading section", 500

# ==================== ERROR HANDLERS ====================
@app.errorhandler(404)
def not_found(e):
    return redirect('/')

@app.errorhandler(500)
def server_error(e):
    return "Internal server error", 500

# ==================== MAIN ====================
if __name__ == '__main__':
    print("="*60)
    print("🚀 FLASH LEARNING - ULTIMATE QUIZ GENERATOR")
    print("="*60)
    print("🌐 Server: http://localhost:5000")
    print("📊 Database: SQLite (existing data preserved)")
    print("📚 Pre-built topics: Computer, History, Science, Math")
    print("✅ Features:")
    print("   - 15 UNIQUE questions per quiz")
    print("   - No repetition within same quiz")
    print("   - Hindi/English support")
    print("   - Submit button with proper scoring")
    print("   - All existing data preserved")
    print("   - FIXED: Edit Profile shows correct user data")
    print("="*60)
    
    # Create directories if not exist
    os.makedirs('static', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    
    print("✅ App ready to run")
    
    # Run app
    app.run(debug=True, host='0.0.0.0', port=5000)