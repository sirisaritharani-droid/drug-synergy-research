
import {
  Dna,
  Activity,
  Database,
  Brain,
  Code,
  Users,
  FlaskConical,
  Microscope,
} from "lucide-react";

function About() {
  return (
    <main className="page about-page">
      <section className="about-hero">
        <p className="eyebrow">ABOUT THE PROJECT · G1452</p>
        <h1>
          Improving Drug Synergy
          <br />
          <span>Prediction in Oncology.</span>
        </h1>
        <p>
          A research project exploring how gene expression
          features and Drug Resistance Signatures can support
          the prediction of synergistic anti-cancer drug
          combinations.
        </p>
      </section>

      <section className="about-section">
        <div className="about-section-heading">
          <p className="eyebrow">PROJECT OVERVIEW</p>
          <h2>Why this research matters</h2>
        </div>
        <p className="about-body">
          Cancer treatment research investigates combinations
          of drugs that may work together more effectively than
          individual treatments. Identifying potentially
          synergistic combinations computationally is a
          challenging research problem.
        </p>
        <p className="about-body">
          This project focuses on incorporating signature-based
          gene expression features into drug combination
          prediction, with the aim of exploring whether molecular
          information can improve predictive modelling.
        </p>
      </section>

      <section className="about-section">
        <div className="about-section-heading">
          <p className="eyebrow">RESEARCH OBJECTIVES</p>
          <h2>What the project aims to explore</h2>
        </div>

        <div className="about-grid">
          <article className="about-card">
            <Dna />
            <h3>Gene Expression Features</h3>
            <p>
              Incorporate gene expression information as
              molecular features for drug synergy research.
            </p>
          </article>

          <article className="about-card">
            <Activity />
            <h3>Resistance Signatures</h3>
            <p>
              Explore Drug Resistance Signatures as additional
              information for combination prediction.
            </p>
          </article>

          <article className="about-card">
            <Brain />
            <h3>Predictive Modelling</h3>
            <p>
              Develop and evaluate machine learning approaches
              for predicting drug combination synergy.
            </p>
          </article>
        </div>
      </section>

      <section className="about-section">
        <div className="about-section-heading">
          <p className="eyebrow">DATA SOURCES</p>
          <h2>Datasets supporting the research</h2>
          <p>
            The project uses the following named data resources.
            Their specific roles and processed outputs will be
            documented alongside the final pipeline.
          </p>
        </div>

        <div className="dataset-list">
          <div className="dataset-item">
            <Database />
            <div>
              <h3>DrugComb</h3>
              <p>
                Drug combination response data for synergy
                research.
              </p>
            </div>
          </div>

          <div className="dataset-item">
            <Microscope />
            <div>
              <h3>GDSC</h3>
              <p>
                Genomics of Drug Sensitivity in Cancer resource.
              </p>
            </div>
          </div>

          <div className="dataset-item">
            <Dna />
            <div>
              <h3>LINCS</h3>
              <p>
                Library of Integrated Network-Based Cellular
                Signatures resource.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section className="about-section methodology-section">
        <div className="about-section-heading">
          <p className="eyebrow">PROPOSED WORKFLOW</p>
          <h2>Research methodology overview</h2>
          <p>
            A high-level view of the planned computational
            workflow. The exact processing and model details
            will follow the implemented project pipeline.
          </p>
        </div>

        <div className="workflow">
          <div className="workflow-step">
            <span>01</span>
            <div>
              <h3>Data Collection</h3>
              <p>Gather relevant drug response and molecular data.</p>
            </div>
          </div>

          <div className="workflow-step">
            <span>02</span>
            <div>
              <h3>Data Processing</h3>
              <p>Prepare and organize the selected research features.</p>
            </div>
          </div>

          <div className="workflow-step">
            <span>03</span>
            <div>
              <h3>Feature Integration</h3>
              <p>Incorporate gene expression and resistance signatures.</p>
            </div>
          </div>

          <div className="workflow-step">
            <span>04</span>
            <div>
              <h3>Model Development</h3>
              <p>Train and evaluate the selected prediction model.</p>
            </div>
          </div>

          <div className="workflow-step">
            <span>05</span>
            <div>
              <h3>Result Interpretation</h3>
              <p>Present model outputs and relevant feature information.</p>
            </div>
          </div>
        </div>
      </section>

      <section className="about-section technology-section">
        <div className="about-section-heading">
          <p className="eyebrow">TECHNOLOGY</p>
          <h2>Tools used in development</h2>
        </div>

        <div className="technology-list">
          <span><Code size={16} /> React</span>
          <span><Code size={16} /> Python</span>
          <span><Code size={16} /> FastAPI</span>
          <span><Brain size={16} /> Machine Learning</span>
        </div>
      </section>

      <section className="about-footer-note">
        <Users size={22} />
        <div>
          <h3>Group G1452</h3>
          <p>
            Collaborative academic project covering frontend
            development, backend development, data processing,
            machine learning, and testing.
          </p>
        </div>
      </section>
    </main>
  );
}

export default About;
