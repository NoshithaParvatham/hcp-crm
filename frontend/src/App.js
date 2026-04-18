import React, { useState } from "react";
import ChatInterface from "./components/ChatInterface";
import LogInteractionForm from "./components/LogInteractionForm";

function App() {
  const [formData, setFormData] = useState({
    doctor_name: "",
    interaction_type: "",
    date: "",
    notes: "",
    sentiment: "",
    follow_up: ""
  });

  return (
    <div style={{
      fontFamily: "Arial, sans-serif",
      backgroundColor: "#f5f7fa",
      minHeight: "100vh",
      padding: "20px"
    }}>
      
      <h1 style={{ textAlign: "center", marginBottom: "30px" }}>
        AI CRM - HCP Module
      </h1>

      <div style={{
        display: "flex",
        gap: "30px",
        justifyContent: "center"
      }}>

        {/* FORM CARD */}
        <div style={{
          backgroundColor: "white",
          padding: "20px",
          borderRadius: "12px",
          width: "40%",
          boxShadow: "0 4px 12px rgba(0,0,0,0.1)"
        }}>
          <LogInteractionForm formData={formData} setFormData={setFormData} />
        </div>

        {/* CHAT CARD */}
        <div style={{
          backgroundColor: "white",
          padding: "20px",
          borderRadius: "12px",
          width: "40%",
          boxShadow: "0 4px 12px rgba(0,0,0,0.1)"
        }}>
          <ChatInterface onFillForm={setFormData} />
        </div>

      </div>
    </div>
  );
}

export default App;