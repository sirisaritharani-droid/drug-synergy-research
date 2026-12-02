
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

  async function handleSubmit(event) {
    event.preventDefault();

    setMessage("");
    setMessageType("");

    // Validate the inputs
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

    // Frontend-only validation demonstration.
    // This does not call the backend or run a prediction.
    setIsLoading(true);

    try {
      await new Promise((resolve) => setTimeout(resolve, 500));

      setMessage(
        "Inputs validated successfully. No prediction has been run. Backend integration is pending."
      );
      setMessageType("success");
    } catch {
      setMessage("Something went wrong while checking the inputs. Please try again.");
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
          information to prepare your prediction request.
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
                Checking Inputs...
              </>
            ) : (
              <>
                Prepare Request <ArrowRight size={17} />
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

          <p className="form-disclaimer">
            This form currently validates input details only.
            Actual predictions require integration with the
            project backend and machine learning model.
          </p>
        </form>

        <aside className="prediction-side">
          <div className="side-icon">
            <Dna size={30} />
          </div>
          <h2>About this analysis</h2>
          <p>
            The project aims to investigate drug combination
            synergy using gene-expression features and
            Drug Resistance Signatures.
          </p>

          <div className="side-detail">
            <Microscope size={19} />
            <span>Gene expression-based features</span>
          </div>

          <div className="side-detail">
            <FlaskConical size={19} />
            <span>Two-drug combination input</span>
          </div>
        </aside>
      </div>
    </main>
  );
}

export default Prediction;
