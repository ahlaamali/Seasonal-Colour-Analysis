import './Steps.css';

function Steps() {
    return (
        <section className="works">
            <hr className="section-divider" />
            <h2>How it works</h2>

            <div className="works-steps">
                <div className="step">
                    <span className="step-icon">◈</span>
                    <h3>Select a palette</h3>
                    <p>Choose your season and subseason.</p>
                </div>

                <div className="step">
                    <span className="step-icon">⇧</span>
                    <h3>Upload a garment</h3>
                    <p>Upload a photo of a clothing item.</p>
                </div>

                <div className="step">
                    <span className="step-icon">✧</span>
                    <h3>Discover your match</h3>
                    <p>Receive complementary colour recommendations if your garment matches your palette.</p>
                </div>
            </div>
        </section>
    );
}

export default Steps;