// Flash Learning - Complete JavaScript File
// File: static/script.js
// UPDATED WITH EDIT PROFILE FIX

let quizState = {
    questions: [],
    answers: {},
    topic: '',
    language: 'english'
};

// ==================== INITIALIZATION ====================
document.addEventListener('DOMContentLoaded', function() {
    console.log('🚀 Flash Learning loaded successfully!');
    
    // Load initial data
    loadUserStats();
    loadRecentActivity();
    setDailyMotivation();
    loadPerformanceChart();
    
    // Setup all event listeners
    setupEventListeners();
    
    // Set current user name
    updateCurrentUserName();
    
    // Store user data from template variables
    storeUserData();
});

// ==================== EVENT LISTENERS ====================
function setupEventListeners() {
    // Language selection
    const languageRadios = document.querySelectorAll('input[name="language"]');
    languageRadios.forEach(radio => {
        radio.addEventListener('change', function() {
            quizState.language = this.value;
            updateUIForLanguage();
        });
    });
    
    // Quick topic buttons
    document.querySelectorAll('.topic-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const topic = this.textContent;
            setTopic(topic);
        });
    });
    
    // Topic input auto-suggest
    const topicInput = document.getElementById('topicInput');
    if (topicInput) {
        topicInput.addEventListener('keydown', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                generateQuiz();
            }
        });
    }
    
    // Edit profile modal close
    const editProfileModal = document.getElementById('editProfileModal');
    if (editProfileModal) {
        editProfileModal.addEventListener('click', function(e) {
            if (e.target === this) {
                hideEditProfile();
            }
        });
    }
}

// ==================== UI UPDATES ====================
function updateUIForLanguage() {
    const topicInput = document.getElementById('topicInput');
    if (topicInput) {
        if (quizState.language === 'hindi') {
            topicInput.placeholder = 'उदाहरण: कंप्यूटर, विज्ञान, गणित, इतिहास...';
            topicInput.classList.add('hindi-placeholder');
        } else {
            topicInput.placeholder = 'Examples: Computer, Science, Math, History...';
            topicInput.classList.remove('hindi-placeholder');
        }
    }
}

function storeUserData() {
    // Store user data from template variables in sessionStorage
    const hiddenFirstName = document.getElementById('hiddenFirstName');
    const hiddenLastName = document.getElementById('hiddenLastName');
    const hiddenClassName = document.getElementById('hiddenClassName');
    const hiddenAge = document.getElementById('hiddenAge');
    
    if (hiddenFirstName && hiddenFirstName.value) {
        sessionStorage.setItem('first_name', hiddenFirstName.value);
    }
    if (hiddenLastName && hiddenLastName.value) {
        sessionStorage.setItem('last_name', hiddenLastName.value);
    }
    if (hiddenClassName && hiddenClassName.value) {
        sessionStorage.setItem('class_name', hiddenClassName.value);
    }
    if (hiddenAge && hiddenAge.value) {
        sessionStorage.setItem('age', hiddenAge.value);
    }
}

function updateCurrentUserName() {
    const userNameElement = document.getElementById('currentUserName');
    if (userNameElement) {
        // Get user name from the template variable (set by Flask)
        const userName = document.querySelector('.welcome-banner h1')?.textContent || 
                        sessionStorage.getItem('user_name') || 
                        'User';
        
        // Extract just the name from welcome message if needed
        let displayName = userName;
        if (userName.includes('Welcome back,')) {
            displayName = userName.replace('Welcome back,', '').replace('! 🎉', '').trim();
        }
        
        userNameElement.textContent = displayName;
        sessionStorage.setItem('user_name', displayName);
    }
}

// ==================== MOTIVATION & STATS ====================
function setDailyMotivation() {
    const motivations = [
        "Learning is a treasure that follows its owner everywhere.",
        "The beautiful thing about learning is that no one can take it away from you.",
        "Education is the most powerful weapon which you can use to change the world.",
        "The capacity to learn is a gift; the ability to learn is a skill; the willingness to learn is a choice.",
        "An investment in knowledge pays the best interest.",
        "Learning never exhausts the mind.",
        "The more that you read, the more things you will know. The more that you learn, the more places you'll go.",
        "Education is not preparation for life; education is life itself.",
        "Develop a passion for learning. If you do, you will never cease to grow.",
        "Learning is not attained by chance, it must be sought for with ardor and attended to with diligence."
    ];
    
    const motivationElement = document.getElementById('dailyMotivation');
    if (motivationElement) {
        motivationElement.textContent = motivations[Math.floor(Math.random() * motivations.length)];
    }
}

function loadPerformanceChart() {
    const chartContainer = document.getElementById('performanceChart');
    if (!chartContainer) return;
    
    // Simulate performance data
    const performances = [65, 80, 92, 75, 88];
    
    chartContainer.innerHTML = '';
    
    performances.forEach((score, index) => {
        const bar = document.createElement('div');
        bar.className = 'performance-bar';
        bar.style.height = `${score}px`;
        bar.title = `Quiz ${index + 1}: ${score}%`;
        
        const label = document.createElement('div');
        label.className = 'bar-label';
        label.textContent = `${score}%`;
        
        bar.appendChild(label);
        chartContainer.appendChild(bar);
    });
}

// ==================== NAVIGATION ====================
function showSection(sectionId) {
    // Hide all sections
    document.querySelectorAll('.content-section').forEach(section => {
        section.classList.remove('active');
    });

    // Remove active class from nav items
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });

    // Show selected section
    const section = document.getElementById(sectionId + 'Section');
    if (section) {
        section.classList.add('active');

        // Set active nav item
        const navItems = document.querySelectorAll('.nav-item');
        navItems.forEach(item => {
            if (item.textContent.includes(getSectionName(sectionId))) {
                item.classList.add('active');
            }
        });

        // Load content for dynamic sections
        if (sectionId !== 'dashboard' && sectionId !== 'quiz') {
            loadSectionContent(sectionId);
        }
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
}

function getSectionName(sectionId) {
    const names = {
        'dashboard': 'Dashboard',
        'quiz': 'Generate Quiz',
        'leaderboard': 'Leaderboard',
        'services': 'Services',
        'about': 'About Us',
        'contact': 'Contact Us'
    };
    return names[sectionId] || sectionId;
}

// ==================== SECTION LOADING ====================
async function loadSectionContent(sectionId) {
    const container = document.getElementById(sectionId + 'Section');
    if (!container) return;

    // Show loading
    container.innerHTML = `
        <div class="quiz-generator-card">
            <div style="text-align: center; padding: 60px;">
                <div class="spinner"></div>
                <p style="margin-top: 20px; color: #666;">Loading ${getSectionName(sectionId)}...</p>
            </div>
        </div>
    `;

    try {
        const response = await fetch(`/get_section_content/${sectionId}`);
        if (response.ok) {
            const html = await response.text();
            container.innerHTML = html;
            
            // Re-attach event listeners for newly loaded content
            if (sectionId === 'contact') {
                setupContactForm();
            }
        } else {
            showError('Error loading content');
        }
    } catch (error) {
        console.error('Error loading section:', error);
        showError('Network error. Please check your connection.');
    }
}

function setupContactForm() {
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            showNotification('Thank you for your message! We will contact you soon.', 'success');
            contactForm.reset();
        });
    }
}

// ==================== USER STATS ====================
async function loadUserStats() {
    try {
        const response = await fetch('/get_user_stats');
        const data = await response.json();

        if (data.success && document.getElementById('statsContainer')) {
            const statsContainer = document.getElementById('statsContainer');
            statsContainer.innerHTML = `
                <div class="stat-card">
                    <i class="fas fa-chart-line" style="color: #00dbde; font-size: 2em;"></i>
                    <div class="stat-value">${data.average_score || 0}%</div>
                    <div class="stat-label">Average Score</div>
                </div>
                <div class="stat-card">
                    <i class="fas fa-trophy" style="color: #ffd700; font-size: 2em;"></i>
                    <div class="stat-value">${data.best_score || 0}%</div>
                    <div class="stat-label">Best Score</div>
                </div>
                <div class="stat-card">
                    <i class="fas fa-file-alt" style="color: #4a00e0; font-size: 2em;"></i>
                    <div class="stat-value">${data.total_quizzes || 0}</div>
                    <div class="stat-label">Quizzes Taken</div>
                </div>
                <div class="stat-card">
                    <i class="fas fa-question-circle" style="color: #fc00ff; font-size: 2em;"></i>
                    <div class="stat-value">${data.total_questions || 0}</div>
                    <div class="stat-label">Questions Answered</div>
                </div>
            `;
        }
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

async function loadRecentActivity() {
    try {
        const response = await fetch('/get_recent_activity');
        const data = await response.json();

        const container = document.getElementById('recentActivity');
        if (container && data.success) {
            if (data.activities && data.activities.length > 0) {
                let html = '<div style="position: relative; padding-left: 30px;">';
                data.activities.forEach((activity, index) => {
                    const colors = ['#4a00e0', '#00dbde', '#fc00ff', '#ff9800', '#28a745'];
                    const color = colors[index % colors.length];

                    html += `
                        <div style="position: relative; margin-bottom: 25px;">
                            <div style="position: absolute; left: -38px; top: 0; width: 16px; height: 16px; background: ${color}; border-radius: 50%; border: 3px solid white; box-shadow: 0 0 0 3px ${color}20;"></div>
                            <div style="background: white; padding: 15px; border-radius: 10px; box-shadow: 0 3px 10px rgba(0,0,0,0.08);">
                                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                                    <div style="font-weight: 600; color: #333;">${activity.topic}</div>
                                    <div style="font-weight: bold; color: ${color}; font-size: 1.1em;">
                                        ${activity.score}%
                                    </div>
                                </div>
                                <div style="display: flex; justify-content: space-between; align-items: center;">
                                    <small style="color: #666;">
                                        <i class="far fa-clock"></i> ${activity.date}
                                    </small>
                                    <small style="color: #888;">${activity.details}</small>
                                </div>
                            </div>
                        </div>
                    `;
                });
                html += '</div>';
                container.innerHTML = html;
            } else {
                container.innerHTML = `
                    <div style="text-align: center; padding: 40px;">
                        <i class="fas fa-history" style="font-size: 3em; color: #ddd; margin-bottom: 15px;"></i>
                        <p style="color: #666;">No recent activity yet.</p>
                        <button onclick="showSection('quiz')" class="topic-btn" style="margin-top: 15px;">
                            <i class="fas fa-brain"></i> Take Your First Quiz
                        </button>
                    </div>
                `;
            }
        }
    } catch (error) {
        console.error('Error loading activity:', error);
    }
}

// ==================== QUIZ FUNCTIONS ====================
function setTopic(topic, language = null) {
    const topicInput = document.getElementById('topicInput');
    if (topicInput) {
        topicInput.value = topic;
        topicInput.focus();
        
        if (language) {
            quizState.language = language;
            updateUIForLanguage();
            
            // Set the radio button
            const radios = document.querySelectorAll('input[name="language"]');
            radios.forEach(radio => {
                if (radio.value === language) {
                    radio.checked = true;
                }
            });
        }
    }
}

function clearInput() {
    const topicInput = document.getElementById('topicInput');
    if (topicInput) {
        topicInput.value = '';
        topicInput.focus();
    }
}

async function generateQuiz() {
    const topicInput = document.getElementById('topicInput');
    const topic = topicInput ? topicInput.value.trim() : '';

    if (!topic) {
        showNotification('Please enter a topic!', 'error');
        return;
    }

    // Get language
    const languageRadios = document.querySelectorAll('input[name="language"]');
    for (let radio of languageRadios) {
        if (radio.checked) {
            quizState.language = radio.value;
            break;
        }
    }

    const generateBtn = document.getElementById('generateBtn');
    if (generateBtn) {
        generateBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Generating...';
        generateBtn.disabled = true;
    }

    // Show loading
    const quizLoading = document.getElementById('quizLoading');
    const quizTaking = document.getElementById('quizTakingSection');
    if (quizLoading) {
        quizLoading.style.display = 'block';
        if (quizTaking) {
            quizTaking.style.display = 'none';
        }
        
        // Animate loading steps
        const steps = document.querySelectorAll('.loading-step');
        steps.forEach(step => step.classList.remove('active'));
        
        let currentStep = 0;
        const stepInterval = setInterval(() => {
            if (currentStep < steps.length) {
                steps[currentStep].classList.add('active');
                currentStep++;
            } else {
                clearInterval(stepInterval);
            }
        }, 800);
    }

    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                topic: topic,
                language: quizState.language
            })
        });

        const data = await response.json();

        if (data.success) {
            quizState.questions = data.questions;
            quizState.topic = data.topic;
            quizState.answers = {};

            // Hide loading, show quiz
            if (quizLoading) {
                quizLoading.style.display = 'none';
            }
            if (quizTaking) {
                quizTaking.style.display = 'block';
            }

            // Update topic
            const quizTopic = document.getElementById('quizTopic');
            if (quizTopic) {
                quizTopic.textContent = data.topic;
                if (data.language === 'hindi') {
                    quizTopic.classList.add('hindi-text');
                } else {
                    quizTopic.classList.remove('hindi-text');
                }
            }

            displayQuestions();
            showNotification('Quiz generated successfully! Answer all questions to submit.', 'success');
        } else {
            showNotification('Error: ' + (data.error || 'Unknown error'), 'error');
            resetGenerateButton();
            hideQuizLoading();
        }
    } catch (error) {
        console.error('Error:', error);
        showNotification('Network error. Please check your connection.', 'error');
        resetGenerateButton();
        hideQuizLoading();
    }
}

function resetGenerateButton() {
    const generateBtn = document.getElementById('generateBtn');
    if (generateBtn) {
        generateBtn.innerHTML = '<i class="fas fa-bolt"></i> GENERATE QUIZ';
        generateBtn.disabled = false;
    }
}

function hideQuizLoading() {
    const quizLoading = document.getElementById('quizLoading');
    if (quizLoading) {
        quizLoading.style.display = 'none';
    }
}

function displayQuestions() {
    const container = document.getElementById('questionsContainer');
    if (!container) return;

    container.innerHTML = '';

    quizState.questions.forEach((question, index) => {
        const questionCard = document.createElement('div');
        questionCard.className = 'question-card animate-card';
        questionCard.style.animationDelay = `${index * 0.1}s`;

        const optionsHtml = question.options.map((option, optIndex) => {
            const letter = String.fromCharCode(65 + optIndex);
            return `
                <div class="option" onclick="selectOption(${index}, '${letter}')">
                    <input type="radio" name="question${index}" id="q${index}opt${letter}">
                    <label for="q${index}opt${letter}">
                        <strong>${letter}.</strong> ${option}
                    </label>
                </div>
            `;
        }).join('');

        questionCard.innerHTML = `
            <div class="question-header">
                <div class="question-number">Question ${question.number}</div>
                <div class="question-type">MCQ</div>
            </div>
            <div class="question-text">${question.question}</div>
            <div class="options-container">${optionsHtml}</div>
        `;

        container.appendChild(questionCard);
    });

    updateProgress();
}

function selectOption(questionIndex, optionLetter) {
    // Remove selected class from all options in this question
    const questionCard = document.querySelector(`#questionsContainer .question-card:nth-child(${questionIndex + 1})`);
    if (questionCard) {
        questionCard.querySelectorAll('.option').forEach(opt => {
            opt.classList.remove('selected');
        });
    }

    // Add selected class to chosen option
    const selectedOption = document.querySelector(`#q${questionIndex}opt${optionLetter}`).parentElement;
    if (selectedOption) {
        selectedOption.classList.add('selected');
    }

    // Check radio button
    const radio = document.getElementById(`q${questionIndex}opt${optionLetter}`);
    if (radio) {
        radio.checked = true;
    }

    // Save answer
    quizState.answers[questionIndex] = optionLetter;
    updateProgress();
}

function updateProgress() {
    const progressBar = document.getElementById('progressBar');
    const progressText = document.getElementById('progressText');
    const submitBtn = document.getElementById('submitBtn');

    if (!progressBar || !progressText || !submitBtn) return;

    const answered = Object.keys(quizState.answers).length;
    const total = quizState.questions.length;
    const percentage = (answered / total) * 100;

    progressBar.style.width = `${percentage}%`;
    progressText.textContent = `${answered}/${total} questions answered`;
    submitBtn.disabled = answered < total;
    
    if (answered === total) {
        submitBtn.innerHTML = '<i class="fas fa-paper-plane"></i> Submit Quiz (Ready!)';
        submitBtn.classList.add('pulse-animation');
    } else {
        submitBtn.innerHTML = '<i class="fas fa-paper-plane"></i> Submit Quiz';
        submitBtn.classList.remove('pulse-animation');
    }
}

async function submitQuiz() {
    const submitBtn = document.getElementById('submitBtn');
    if (!submitBtn) return;

    // Check if all questions are answered
    const answered = Object.keys(quizState.answers).length;
    const total = quizState.questions.length;
    
    if (answered < total) {
        showNotification(`Please answer all ${total} questions before submitting!`, 'error');
        return;
    }

    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Submitting...';
    submitBtn.disabled = true;

    try {
        const response = await fetch('/submit', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                answers: quizState.answers,
                questions: quizState.questions,
                topic: quizState.topic,
                language: quizState.language
            })
        });

        const data = await response.json();

        if (data.success) {
            showResults(data);
            loadUserStats();
            loadRecentActivity();
            loadPerformanceChart();
            showNotification(`Quiz submitted successfully! Score: ${data.score}/${data.total} (${data.percentage}%)`, 'success');
        } else {
            showNotification('Error: ' + data.error, 'error');
            resetSubmitButton();
        }
    } catch (error) {
        console.error('Error:', error);
        showNotification('Error submitting quiz. Please try again.', 'error');
        resetSubmitButton();
    }
}

function resetSubmitButton() {
    const submitBtn = document.getElementById('submitBtn');
    if (submitBtn) {
        submitBtn.innerHTML = '<i class="fas fa-paper-plane"></i> Submit Quiz';
        submitBtn.disabled = false;
        submitBtn.classList.remove('pulse-animation');
    }
}

function showResults(data) {
    const container = document.getElementById('questionsContainer');
    if (!container) return;

    const percentage = data.percentage;
    const score = data.score;
    const total = data.total;

    // Determine result color and message
    let resultColor, resultEmoji, resultMessage;
    if (percentage >= 90) {
        resultColor = '#28a745';
        resultEmoji = '🎉';
        resultMessage = 'Excellent!';
    } if (percentage >= 70) {
        resultColor = '#ffc107';
        resultEmoji = '👍';
        resultMessage = 'Good Job!';
    } if (percentage >= 50) {
        resultColor = '#fd7e14';
        resultEmoji = '📚';
        resultMessage = 'Keep Learning!';
    } else {
        resultColor = '#dc3545';
        resultEmoji = '💪';
        resultMessage = 'Try Again!';
    }

    let resultsHtml = `
        <div style="text-align: center; padding: 30px; background: white; border-radius: 15px; margin-bottom: 20px; border: 3px solid ${resultColor}; box-shadow: 0 5px 15px ${resultColor}20;">
            <h2 style="color: ${resultColor};">
                ${resultEmoji} ${resultMessage}
            </h2>
            <p style="font-size: 1.2em; margin: 20px 0;">
                You scored <strong>${score}/${total}</strong> (${percentage}%)
            </p>
            <div style="display: flex; justify-content: center; margin: 20px 0;">
                <div class="score-circle" style="width: 120px; height: 120px; border-radius: 50%; border: 8px solid ${resultColor}; display: flex; align-items: center; justify-content: center; font-size: 2em; font-weight: bold; color: ${resultColor};">
                    ${percentage}%
                </div>
            </div>
            <h3 style="margin-top: 30px;">Detailed Results:</h3>
    `;

    data.results.forEach((result, index) => {
        const isCorrect = result.is_correct;
        const userAnswerLetter = result.user_answer;
        const correctAnswerLetter = result.correct_answer;
        
        // Get the actual answer text
        let userAnswerText = userAnswerLetter;
        let correctAnswerText = correctAnswerLetter;
        
        if (quizState.questions[index]) {
            const optionIndex = userAnswerLetter.charCodeAt(0) - 65;
            if (quizState.questions[index].options[optionIndex]) {
                userAnswerText = quizState.questions[index].options[optionIndex];
            }
            
            const correctIndex = correctAnswerLetter.charCodeAt(0) - 65;
            if (quizState.questions[index].options[correctIndex]) {
                correctAnswerText = quizState.questions[index].options[correctIndex];
            }
        }
        
        resultsHtml += `
            <div style="margin: 15px 0; padding: 15px; border-left: 5px solid ${isCorrect ? '#28a745' : '#dc3545'}; background: ${isCorrect ? '#f8fff9' : '#fff8f8'}; border-radius: 5px; box-shadow: 0 2px 5px rgba(0,0,0,0.05);">
                <p style="font-weight: 600; color: #333; margin-bottom: 10px;">
                    <strong>Q${index + 1}:</strong> ${result.question}
                </p>
                <p style="color: ${isCorrect ? '#28a745' : '#dc3545'}; margin: 5px 0;">
                    <i class="fas fa-${isCorrect ? 'check' : 'times'}"></i>
                    Your answer: ${userAnswerLetter}. ${userAnswerText}
                </p>
                ${!isCorrect ? `
                    <p style="color: #28a745; margin: 5px 0;">
                        <i class="fas fa-check"></i> 
                        Correct answer: ${correctAnswerLetter}. ${correctAnswerText}
                    </p>
                ` : ''}
                <p style="color: #666; font-size: 0.9em; margin-top: 10px; padding: 10px; background: #f8f9fa; border-radius: 5px; border-left: 3px solid #4a00e0;">
                    <i class="fas fa-info-circle" style="color: #4a00e0;"></i> 
                    ${result.explanation || 'This is the correct answer based on verified knowledge.'}
                </p>
            </div>
        `;
    });

    resultsHtml += `
        <div style="margin-top: 30px; display: flex; gap: 15px; justify-content: center; flex-wrap: wrap;">
            <button onclick="closeQuiz()" class="generate-btn" style="padding: 12px 25px;">
                <i class="fas fa-redo"></i> Take Another Quiz
            </button>
            <button onclick="showSection('dashboard')" class="clear-btn" style="padding: 12px 25px;">
                <i class="fas fa-home"></i> Back to Dashboard
            </button>
            <button onclick="showSection('leaderboard')" class="generate-btn" style="background: linear-gradient(135deg, #ffc107 0%, #ff9800 100%); padding: 12px 25px;">
                <i class="fas fa-trophy"></i> View Leaderboard
            </button>
        </div>
    `;

    container.innerHTML = resultsHtml;
    
    // Hide submit button
    const submitBtn = document.getElementById('submitBtn');
    if (submitBtn) {
        submitBtn.style.display = 'none';
    }
    
    // Scroll to results
    container.scrollIntoView({ behavior: 'smooth' });
}

function closeQuiz() {
    const quizTaking = document.getElementById('quizTakingSection');
    if (quizTaking) {
        quizTaking.style.display = 'none';
    }
    
    // Reset quiz state
    quizState = {
        questions: [],
        answers: {},
        topic: '',
        language: quizState.language
    };
    
    resetGenerateButton();
    resetSubmitButton();
    
    // Show submit button again
    const submitBtn = document.getElementById('submitBtn');
    if (submitBtn) {
        submitBtn.style.display = 'block';
    }
    
    // Clear questions container
    const container = document.getElementById('questionsContainer');
    if (container) {
        container.innerHTML = '';
    }
    
    // Reset progress
    const progressBar = document.getElementById('progressBar');
    const progressText = document.getElementById('progressText');
    if (progressBar) progressBar.style.width = '0%';
    if (progressText) progressText.textContent = '0/15 questions answered';
}

// ==================== PROFILE FUNCTIONS ====================
async function showEditProfile() {
    const modal = document.getElementById('editProfileModal');
    if (modal) {
        // Show loading state
        modal.style.display = 'flex';
        document.getElementById('editFirstName').value = 'Loading...';
        document.getElementById('editLastName').value = 'Loading...';
        document.getElementById('editClassName').value = 'Loading...';
        document.getElementById('editAge').value = '';
        
        try {
            // Fetch current user data from server
            const response = await fetch('/get_profile_data');
            const data = await response.json();
            
            if (data.success) {
                // Fill current values
                document.getElementById('editFirstName').value = data.first_name || '';
                document.getElementById('editLastName').value = data.last_name || '';
                document.getElementById('editClassName').value = data.class_name || '';
                document.getElementById('editAge').value = data.age || '';
                
                // Update session storage
                sessionStorage.setItem('first_name', data.first_name);
                sessionStorage.setItem('last_name', data.last_name);
                sessionStorage.setItem('class_name', data.class_name);
                sessionStorage.setItem('age', data.age);
                sessionStorage.setItem('user_name', data.full_name);
                
                // Update current user name display
                const userNameElement = document.getElementById('currentUserName');
                if (userNameElement && data.full_name) {
                    userNameElement.textContent = data.full_name;
                }
                
                // Update welcome banner if exists
                const welcomeText = document.querySelector('.welcome-banner h1');
                if (welcomeText && data.full_name) {
                    welcomeText.textContent = `Welcome back, ${data.full_name}! 🎉`;
                }
            } else {
                showNotification('Error loading profile: ' + data.error, 'error');
                // Use fallback values
                document.getElementById('editFirstName').value = sessionStorage.getItem('first_name') || '';
                document.getElementById('editLastName').value = sessionStorage.getItem('last_name') || '';
                document.getElementById('editClassName').value = sessionStorage.getItem('class_name') || '';
                document.getElementById('editAge').value = sessionStorage.getItem('age') || '';
            }
        } catch (error) {
            console.error('Error loading profile:', error);
            showNotification('Error loading profile data', 'error');
            
            // Fallback to session storage
            document.getElementById('editFirstName').value = sessionStorage.getItem('first_name') || '';
            document.getElementById('editLastName').value = sessionStorage.getItem('last_name') || '';
            document.getElementById('editClassName').value = sessionStorage.getItem('class_name') || '';
            document.getElementById('editAge').value = sessionStorage.getItem('age') || '';
        }
        
        // Focus on first field
        setTimeout(() => {
            document.getElementById('editFirstName').focus();
            document.getElementById('editFirstName').select();
        }, 100);
    }
}

function hideEditProfile() {
    const modal = document.getElementById('editProfileModal');
    if (modal) {
        modal.style.display = 'none';
    }
}

async function saveProfile() {
    const firstName = document.getElementById('editFirstName').value.trim();
    const lastName = document.getElementById('editLastName').value.trim();
    const className = document.getElementById('editClassName').value.trim();
    const age = document.getElementById('editAge').value.trim();

    if (!firstName || !lastName || !className || !age) {
        showNotification('Please fill in all fields', 'error');
        return;
    }

    // Validate age
    const ageNum = parseInt(age);
    if (isNaN(ageNum) || ageNum < 1 || ageNum > 120) {
        showNotification('Please enter a valid age between 1 and 120', 'error');
        return;
    }

    try {
        const response = await fetch('/edit_profile', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                first_name: firstName,
                last_name: lastName,
                class_name: className,
                age: ageNum
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('Profile updated successfully!', 'success');
            
            // Update ALL user name displays
            const userNameElement = document.getElementById('currentUserName');
            if (userNameElement) {
                userNameElement.textContent = data.user_name;
            }
            
            // Update in session storage
            sessionStorage.setItem('user_name', data.user_name);
            sessionStorage.setItem('first_name', firstName);
            sessionStorage.setItem('last_name', lastName);
            sessionStorage.setItem('class_name', className);
            sessionStorage.setItem('age', age);
            
            // Update welcome banner
            const welcomeText = document.querySelector('.welcome-banner h1');
            if (welcomeText) {
                welcomeText.textContent = `Welcome back, ${data.user_name}! 🎉`;
            }
            
            hideEditProfile();
            
            // Refresh stats
            loadUserStats();
            loadRecentActivity();
        } else {
            showNotification('Error: ' + data.error, 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showNotification('Error updating profile', 'error');
    }
}

// ==================== NOTIFICATION SYSTEM ====================
function showNotification(message, type = 'info') {
    // Remove existing notifications
    const existingNotifications = document.querySelectorAll('.notification');
    existingNotifications.forEach(notification => notification.remove());
    
    const colors = {
        'success': '#28a745',
        'error': '#dc3545',
        'info': '#17a2b8',
        'warning': '#ffc107'
    };
    
    const icons = {
        'success': 'fa-check-circle',
        'error': 'fa-exclamation-circle',
        'info': 'fa-info-circle',
        'warning': 'fa-exclamation-triangle'
    };
    
    const notification = document.createElement('div');
    notification.className = 'notification';
    notification.style.background = colors[type] || colors.info;
    notification.innerHTML = `
        <i class="fas ${icons[type] || icons.info}" style="margin-right: 10px;"></i>
        ${message}
    `;
    
    document.body.appendChild(notification);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            notification.remove();
        }
    }, 5000);
}

function showError(message) {
    showNotification(message, 'error');
}

// ==================== GLOBAL FUNCTIONS ====================
window.submitContactForm = function() {
    const name = document.getElementById('contactName')?.value;
    const email = document.getElementById('contactEmail')?.value;
    const subject = document.getElementById('contactSubject')?.value;
    const message = document.getElementById('contactMessage')?.value;
    
    if (!name || !email || !subject || !message) {
        showNotification('Please fill in all fields', 'error');
        return;
    }
    
    if (!email.includes('@') || !email.includes('.')) {
        showNotification('Please enter a valid email address', 'error');
        return;
    }
    
    showNotification('Thank you for your message! We will contact you soon.', 'success');
    
    // Reset form
    const form = document.getElementById('contactForm');
    if (form) form.reset();
}

window.refreshLeaderboard = function() {
    loadSectionContent('leaderboard');
    showNotification('Leaderboard refreshed!', 'info');
}

window.showNotification = showNotification;
window.showSection = showSection;

// ==================== KEYBOARD SHORTCUTS ====================
document.addEventListener('keydown', function(e) {
    // Ctrl+G to generate quiz
    if (e.ctrlKey && e.key === 'g') {
        e.preventDefault();
        generateQuiz();
    }
    
    // Ctrl+S to submit quiz
    if (e.ctrlKey && e.key === 's') {
        e.preventDefault();
        const submitBtn = document.getElementById('submitBtn');
        if (submitBtn && !submitBtn.disabled) {
            submitQuiz();
        }
    }
    
    // Escape to close modals and quiz
    if (e.key === 'Escape') {
        // Close edit profile modal
        const editProfileModal = document.getElementById('editProfileModal');
        if (editProfileModal && editProfileModal.style.display === 'flex') {
            hideEditProfile();
        }
        
        // Close quiz
        const quizTaking = document.getElementById('quizTakingSection');
        if (quizTaking && quizTaking.style.display === 'block') {
            closeQuiz();
        }
    }
});

// ==================== UTILITY FUNCTIONS ====================
function formatDate(date) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(date).toLocaleDateString('en-US', options);
}

function getRandomColor() {
    const colors = ['#4a00e0', '#00dbde', '#fc00ff', '#ff9800', '#28a745'];
    return colors[Math.floor(Math.random() * colors.length)];
}

// ==================== LOADING ANIMATIONS ====================
function startLoadingAnimation(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.classList.add('loading');
    }
}

function stopLoadingAnimation(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.classList.remove('loading');
    }
}

// ==================== INITIALIZE ON LOAD ====================
// Make sure all functions are available globally
window.setTopic = setTopic;
window.clearInput = clearInput;
window.generateQuiz = generateQuiz;
window.submitQuiz = submitQuiz;
window.selectOption = selectOption;
window.closeQuiz = closeQuiz;
window.showEditProfile = showEditProfile;
window.hideEditProfile = hideEditProfile;
window.saveProfile = saveProfile;
window.refreshLeaderboard = refreshLeaderboard;