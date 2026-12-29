function SkillList({ title, skills, className, emptyText }) {
  return (
    <div>
      <h3>{title} ({skills.length})</h3>
      {skills.length === 0 ? (
        <p className="muted">{emptyText}</p>
      ) : (
        <ul className="skills">
          {skills.map((skill) => (
            <li key={skill} className={className}>{skill}</li>
          ))}
        </ul>
      )}
    </div>
  );
}

function Education({ education }) {
  const { required, found, fields, meets_requirement: meets } = education;
  const yours = found.length > 0 ? found.join(", ") : "No degree found";

  return (
    <div>
      <h3>Education</h3>
      <p>
        Your resume: {yours}
        {fields.length > 0 && ` (${fields.join(", ")})`}
      </p>
      <p>Job asks for: {required.length > 0 ? required.join(" or ") : "no degree named"}</p>
      {meets === true && <p><span className="have">You meet this</span></p>}
      {meets === false && <p className="error">Below what the job asks for</p>}
    </div>
  );
}

export default function MatchResult({ result }) {
  return (
    <section className="sheet" aria-live="polite">
      <h2>{result.title}, {result.company}</h2>
      <p className="score">
        <strong>{result.score}</strong> out of 100
      </p>
      <SkillList
        title="On your resume"
        skills={result.matched_skills}
        className="have"
        emptyText="None of the skills in this job were found."
      />
      <SkillList
        title="Not on your resume"
        skills={result.missing_skills}
        className="need"
        emptyText="Nothing is missing."
      />
      {result.education && <Education education={result.education} />}
      {/* <p className="muted">Saved to your tracker.</p> */}
    </section>
  );
}
