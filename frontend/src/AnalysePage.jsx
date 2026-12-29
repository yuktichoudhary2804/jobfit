import {useState} from "react";
import {createAnalysis} from "./api.jsx";
import MatchResult from "./MatchResult.jsx";

const MAX_FILE_SIZE = 5 * 1024 * 1024; // 5 MB

export default function AnalysePage(){
    const [result, setResult] = useState(null);
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);
    async function handleSubmit(event){
        event.preventDefault();
        const formData = new FormData(event.currentTarget);
        setError("");
        setResult(null);

        if(formData.get("file").size>MAX_FILE_SIZE){
            setError("File size exceeds the maximum limit of 5 MB.");
            return;
    } 
    setLoading(true);
    try{
        setResult(await createAnalysis(formData));
    }
    catch(error){
        setError(error.message);
    }
    finally{
        setLoading(false);
    }
}
return(
    <div className="analyse">
      <form className="sheet" onSubmit={handleSubmit}>
        <h1>Does your resume fit this job?</h1>
        <label>
          Resume (PDF, up to 5 MB)
          <input type="file" name="file" accept="application/pdf" required />
        </label>
        <div className="row">
          <label>
            Job title
            <input name="title" maxLength={200} required />
          </label>
          <label>
            Company
            <input name="company" maxLength={200} required />
          </label>
        </div>
        <label>
          Job description
          <textarea name="jd_text" rows={10} required />
        </label>

        <button type="submit" disabled={loading}>
          {loading ? "Checking…" : "Check my fit"}
        </button>
        {error && <p className="error" role="alert">{error}</p>}
      </form>

      {result && <MatchResult result={result} />}
    </div>
);
}
