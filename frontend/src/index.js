
import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';
import CalendarManagement from './pages/CalendarManagement'; // Import the new page

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <App />
    {/* Example of how to route to the new page - actual routing setup will depend on your routing library */}
    {/* <BrowserRouter>
      <Routes>
        <Route path="/calendar" element={<CalendarManagement />} />
      </Routes>
    </BrowserRouter> */}
  </React.StrictMode>
);
