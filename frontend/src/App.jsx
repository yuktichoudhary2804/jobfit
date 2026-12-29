import { NavLink, Route, Routes } from 'react-router-dom'
import AnalysePage from './AnalysePage.jsx'

export default function App(){
  return (
    <>
      <header className="topbar">
        <span className="brand">JobFit</span>
        <nav>
          <NavLink to="/">Check a Job</NavLink>
          {/* <NavLink to="/tracker">Tracker</NavLink> */}
          {/* <NavLink to="/gaps">Gaps</NavLink> */}
        </nav>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<AnalysePage />} />
          <Route path="/tracker" element={<p>Tracker comes next</p>} />
          <Route path="/gaps" element={<p>Skills gap come after that.</p>} />
        </Routes>
      </main>
    </>
  );
}
