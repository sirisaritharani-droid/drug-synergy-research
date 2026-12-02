
import { Link } from "react-router-dom";
import {
  Dna,
  Microscope,
  Activity,
  Brain,
  ArrowRight,
  ShieldCheck,
} from "lucide-react";

function Home() {
  return (
    <main className="home-page">
      <section className="hero">
        <p className="eyebrow">G1452 · ONCOLOGY RESEARCH</p>

        <h1>
          Understanding Drug
          <br />
          <span>Synergy Through Data.</span>
        </h1>

        <p className="hero-description">
          An integrated research platform exploring synergistic
          anti-cancer drug combinations using gene expression
          signatures and machine learning.
        </p>

        <div className="hero-actions">
          <Link to="/predict" className="primary-btn">
            Explore Prediction <ArrowRight size={17} />
          </Link>
          <Link to="/about" className="secondary-btn">
            Learn About Project
          </Link>
        </div>

        <p className="hero-note">
          <ShieldCheck size={15} />
          Academic research prototype · Not for clinical use
        </p>
      </section>

      <section className="features-section">
        <div className="section-heading">
          <p className="eyebrow">CORE COMPONENTS</p>
          <h2>Connecting molecular data with drug response</h2>
          <p>
            Explore the key research components behind our
            drug combination prediction approach.
          </p>
        </div>

        <div className="info-grid">
          <article className="info-card">
            <Dna size={28} />
            <h3>Gene Expression</h3>
            <p>
              Study gene expression patterns that may help
              characterize cellular responses to treatment.
            </p>
          </article>

          <article className="info-card">
            <Activity size={28} />
            <h3>Drug Resistance Signatures</h3>
            <p>
              Explore resistance-associated molecular
              signatures as additional predictive features.
            </p>
          </article>

          <article className="info-card">
            <Brain size={28} />
            <h3>Machine Learning</h3>
            <p>
              Apply computational models to investigate
              potential synergistic drug combinations.
            </p>
          </article>
        </div>
      </section>

      <section className="research-banner">
        <div>
          <p className="eyebrow">OUR RESEARCH FOCUS</p>
          <h2>Moving towards signature-based prediction.</h2>
          <p>
            Combining molecular information and drug response
            data to support research into cancer drug synergy.
          </p>
        </div>
        <Microscope size={65} strokeWidth={1.2} />
      </section>
    </main>
  );
}

export default Home;
