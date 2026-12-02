
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import {
  Activity,
  Dna,
  FlaskConical,
  Brain,
} from "lucide-react";

// Illustrative UI data only — not actual model predictions.
const sampleData = [
  { feature: "Feature A", value: 72 },
  { feature: "Feature B", value: 58 },
  { feature: "Feature C", value: 84 },
  { feature: "Feature D", value: 46 },
];

function Results() {
  return (
    <main className="page results-page">
      <div className="results-heading">
        <p className="eyebrow">ANALYSIS DASHBOARD</p>
        <h1>Prediction Results</h1>
        <p>
          Review the output and molecular feature information
          associated with a drug combination analysis.
        </p>
      </div>

      <div className="demo-notice">
        <strong>Illustrative dashboard preview</strong>
        <p>
          The chart below uses sample values to demonstrate the
          interface. It is not a real prediction or experimental result.
        </p>
      </div>

      <section className="result-cards">
        <article className="result-card">
          <Activity size={23} />
          <p className="result-label">Synergy Score</p>
          <h2>--</h2>
          <span>Awaiting model output</span>
        </article>

        <article className="result-card">
          <FlaskConical size={23} />
          <p className="result-label">Prediction Category</p>
          <h2>--</h2>
          <span>Awaiting model output</span>
        </article>

        <article className="result-card">
          <Dna size={23} />
          <p className="result-label">Cell Line</p>
          <h2>--</h2>
          <span>Awaiting prediction request</span>
        </article>
      </section>

      <section className="chart-card">
        <div className="chart-heading">
          <div>
            <h2>Feature Visualization</h2>
            <p>Illustrative sample values for layout preview</p>
          </div>
          <Brain size={25} />
        </div>

        <div className="chart-container">
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={sampleData}>
              <CartesianGrid strokeDasharray="3 3" vertical={false} />
              <XAxis dataKey="feature" />
              <YAxis domain={[0, 100]} />
              <Tooltip />
              <Bar
                dataKey="value"
                fill="#333333"
                radius={[5, 5, 0, 0]}
              />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <p className="chart-disclaimer">
          Sample chart values are placeholders and do not represent
          gene expression measurements or model feature importance.
        </p>
      </section>

      <section className="result-details">
        <article className="detail-card">
          <Dna size={23} />
          <h2>Gene Expression Features</h2>
          <p>
            Model-derived gene expression information will be
            displayed here after integration.
          </p>
        </article>

        <article className="detail-card">
          <Activity size={23} />
          <h2>Drug Resistance Signatures</h2>
          <p>
            Validated Drug Resistance Signature information will
            be displayed here after integration.
          </p>
        </article>
      </section>
    </main>
  );
}

export default Results;
