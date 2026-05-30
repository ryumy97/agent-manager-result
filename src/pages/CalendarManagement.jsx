
import React from "react";
import FullCalendar from "@fullcalendar/react";
import dayGridPlugin from "@fullcalendar/daygrid";

function CalendarManagement() {
  const events = [
    { title: "Meeting", start: new Date(2023, 10, 11), end: new Date(2023, 10, 12) },
  ];

  return (
    <div className="calendar-management">
      <h1>Calendar Management</h1>
      <FullCalendar
        plugins={[dayGridPlugin]}
        initialView="dayGridMonth"
        events={events}
      />
    </div>
  );
}

export default CalendarManagement;
