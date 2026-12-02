
import { useState } from "react";
import {
  Dna,
  FlaskConical,
  Microscope,
  ArrowRight,
  LoaderCircle,
  AlertCircle,
  CheckCircle2,
} from "lucide-react";

function Prediction() {
  const [drugA, setDrugA] = useState("");
  const [drugB, setDrugB] = useState("");
  const [cellLine, setCellLine] = useState("");

  const [isLoading, setIsLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [messageType, setMessageType] = useState("");
  const [prediction, setPrediction] = useState(null);

  async function handleSubmit(event) {
    event.preventDefault();

    setMessage("");
    setMessageType("");
    setPrediction(null);

    if (!drugA.trim() || !drugB.trim() || !cellLine.trim()) {
      setMessage("Please complete all three fields.");
      setMessageType("error");
      return;
    }

    if (drugA.trim().toLowerCase() === drugB.trim().toLowerCase()) {
      setMessage("Please enter two different drug names.");
      setMessageType("error");
      return;
    }

    setIsLoading(true);

    try {
      const response = await fetch("/api/v1/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          drug_a: drugA.trim(),
          drug_b: drugB.trim(),
          cell_line: cellLine.trim(),
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "Prediction request failed."
        );
      }

      setPrediction(data);
      setMessage("Prediction generated successfully.");
      setMessageType("success");
    } catch (error) {
      setMessage(
        error.message || "Unable to connect to the prediction service."
      );
      setMessageType("error");
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="page prediction-page">
      <div className="prediction-heading">
        <p className="eyebrow">DRUG COMBINATION ANALYSIS</p>
        <h1>Drug Synergy Prediction</h1>
        <p>
          Enter the drug combination and cancer cell line
          information to generate a machine learning prediction.
        </p>
      </div>

      <div className="prediction-layout">
        <form className="form-card prediction-form" onSubmit={handleSubmit}>
          <div className="form-title">
            <FlaskConical size={23} />
            <div>
              <h2>Prediction Inputs</h2>
              <p>Provide the details for your analysis.</p>
            </div>
          </div>

          <div className="form-field">
            <label htmlFor="drugA">First Drug</label>
            <input
              id="drugA"
              type="text"
              placeholder="Enter first drug name"
              value={drugA}
              onChange={(e) => setDrugA(e.target.value)}
              required
              disabled={isLoading}
            />
          </div>

          <div className="form-field">
            <label htmlFor="drugB">Second Drug</label>
            <input
              id="drugB"
              type="text"
              placeholder="Enter second drug name"
              value={drugB}
              onChange={(e) => setDrugB(e.target.value)}
              required
              disabled={isLoading}
            />
          </div>

          <div className="form-field">
            <label htmlFor="cellLine">Cancer Cell Line</label>
            <input
              id="cellLine"
              type="text"
              placeholder="Enter cancer cell line"
              value={cellLine}
              onChange={(e) => setCellLine(e.target.value)}
              required
              disabled={isLoading}
            />
          </div>

          <button
            type="submit"
            className="primary-btn submit-btn"
            disabled={isLoading}
          >
            {isLoading ? (
              <>
                <LoaderCircle className="loading-icon" size={17} />
                Generating Prediction...
              </>
            ) : (
              <>
                Predict Synergy <ArrowRight size={17} />
              </>
            )}
          </button>

          {message && (
            <div
              className={`form-message ${messageType}`}
              role="status"
              aria-live="polite"
            >
              {messageType === "success" ? (
                <CheckCircle2 size={18} />
              ) : (
                <AlertCircle size={18} />
              )}
              <span>{message}</span>
            </div>
          )}

          {prediction && (
            <div className="prediction-result">
              <h2>Prediction Result</h2>
              <p>Predicted ZIP Synergy Score</p>
              <h3>{prediction.predicted_synergy_zip}</h3>
              <p>
                {prediction.drug_a} + {prediction.drug_b}
              </p>
              <p>Cell line: {prediction.cell_line}</p>
              <p>Model: {prediction.model}</p>
            </div>
          )}

          <p className="form-disclaimer">
            Predictions are computational estimates for research purposes
            and are not clinical recommendations.
          </p>
        </form>

        <aside className="prediction-side">
          <div className="side-icon">
            <Dna size={30} />
          </div>
          <h2>About this analysis</h2>
          <p>
            Investigate drug combination synergy using DrugComb
            synergy data and GDSC2 monotherapy response features.
          </p>

          <div className="side-detail">
            <Microscope size={19} />
            <span>GDSC2 response features</span>
          </div>

          <div className="side-detail">
            <FlaskConical size={19} />
            <span>Two-drug combination analysis</span>
          </div>
        </aside>
      </div>
    </main>
  );
}

export default Prediction;
