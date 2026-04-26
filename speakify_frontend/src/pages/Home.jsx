import { Link } from 'react-router-dom'

function Home() {
  return (
    <main className="home-page-rich">
      {/* Hero Section */}
      <section className="hero-rich">
        <div className="hero-rich-content">
          <p className="eyebrow fade-in-up">Welcome to VoiceBridge</p>
          <h1 className="fade-in-up delay-1">Fluency built just for you.</h1>
          <p className="hero-subtitle fade-in-up delay-2">
            AI-powered personalized lessons that adapt to your weaknesses, transforming your English speaking skills faster than ever before.
          </p>
          <div className="hero-actions fade-in-up delay-3">
            <Link className="button button-large shadow-glow" to="/signup">
              Get Started for Free
            </Link>
            <Link className="button button-secondary button-large" to="/assessment">
              Take Diagnostic Test
            </Link>
          </div>
        </div>
        <div className="hero-rich-visual fade-in-scale delay-2">
           <div className="glass-card mockup-card">
              <div className="mockup-header">
                <span className="dot dot-red"></span>
                <span className="dot dot-yellow"></span>
                <span className="dot dot-green"></span>
              </div>
              <div className="mockup-body">
                 <h3>Daily Goal</h3>
                 <div className="progress-bar-container">
                    <div className="progress-bar-fill" style={{width: '75%'}}></div>
                 </div>
                 <p className="mockup-text">You are 15 mins away from your goal!</p>
                 <div className="mockup-lesson">
                    <span className="lesson-icon">🎙️</span>
                    <div className="lesson-info">
                       <strong>Speaking Practice</strong>
                       <span>Restaurant Scenario</span>
                    </div>
                 </div>
              </div>
           </div>
           {/* Decorative elements */}
           <div className="blob blob-1"></div>
           <div className="blob blob-2"></div>
        </div>
      </section>

      {/* Features Section */}
      <section className="features-rich">
        <div className="section-header">
          <h2>The VoiceBridge Method</h2>
          <p>Everything you need to master spoken English, combined in one intelligent platform.</p>
        </div>
        <div className="features-grid">
          <article className="feature-card glass-panel hover-lift">
            <div className="feature-icon bg-gradient-1">📋</div>
            <h3>Smart Assessment</h3>
            <p>Our quick diagnostic test determines your precise English level using CEFR standards, pinpointing exact areas for improvement.</p>
          </article>
          <article className="feature-card glass-panel hover-lift">
            <div className="feature-icon bg-gradient-2">🧠</div>
            <h3>AI-Generated Roadmap</h3>
            <p>We instantly build a personalized learning journey based on your weak areas. No two students have the exact same curriculum.</p>
          </article>
          <article className="feature-card glass-panel hover-lift">
            <div className="feature-icon bg-gradient-3">🗣️</div>
            <h3>Real-world Practice</h3>
            <p>Practice with voice-enabled AI in real-world scenarios. Build vocabulary and confidence before talking to real humans.</p>
          </article>
        </div>
      </section>

      {/* How it works Section */}
      <section className="how-it-works-rich">
        <div className="section-header">
          <h2>How it Works</h2>
        </div>
        <div className="steps-container">
          <div className="step-item">
            <div className="step-number">1</div>
            <div className="step-content">
              <h3>Take the Test</h3>
              <p>Answer a few questions to let our AI assess your grammar, vocabulary, and pronunciation.</p>
            </div>
          </div>
          <div className="step-connector"></div>
          <div className="step-item">
            <div className="step-number">2</div>
            <div className="step-content">
              <h3>Get Your Plan</h3>
              <p>Receive a custom daily roadmap with bite-sized lessons perfectly tailored to your current level.</p>
            </div>
          </div>
          <div className="step-connector"></div>
          <div className="step-item">
            <div className="step-number">3</div>
            <div className="step-content">
              <h3>Start Speaking</h3>
              <p>Engage in interactive voice lessons and see your fluency skyrocket day by day.</p>
            </div>
          </div>
        </div>
      </section>

      {/* Social Proof / Testimonial */}
      <section className="testimonial-rich">
         <div className="testimonial-content">
            <div className="quote-mark">"</div>
            <p className="quote-text">VoiceBridge changed everything. The AI noticed I was struggling with past tenses and instantly generated specific scenarios to help me practice them. I passed my interview thanks to this!</p>
            <div className="quote-author">
               <div className="author-avatar">👩‍💼</div>
               <div className="author-info">
                  <strong>Sarah J.</strong>
                  <span>Software Engineer</span>
               </div>
            </div>
         </div>
      </section>

      {/* CTA Section */}
      <section className="cta-bottom-rich">
        <div className="cta-glass-panel">
          <h2>Ready to unlock your fluency?</h2>
          <p>Join thousands of learners achieving their goals with personalized AI tutoring.</p>
          <div className="cta-actions">
             <Link className="button button-large shadow-glow" to="/signup">
                Create Free Account
             </Link>
          </div>
        </div>
      </section>
    </main>
  )
}

export default Home
