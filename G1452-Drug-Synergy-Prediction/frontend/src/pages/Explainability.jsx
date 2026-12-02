function Explainability() {
  return (
    <main className="page">
      <h1>Model Explainability</h1>

      <p>
        Understand the molecular features associated
        with predicted drug synergy.
      </p>

      <section className="info-card">
        <h2>Gene Expression Features</h2>
        <p>
          Important gene-expression features will
          be displayed using model-provided results.
        </p>
      </section>

      <section className="info-card">
        <h2>Drug Resistance Signatures</h2>
        <p>
          DRS feature contributions and relevant
          biological insights will appear here.
        </p>
      </section>

      <section className="info-card">
        <h2>Biological Pathways</h2>
        <p>
          Pathway-level insights will be shown
          when available from the analysis pipeline.
        </p>
      </section>
    </main>
  );
}

export default Explainability;