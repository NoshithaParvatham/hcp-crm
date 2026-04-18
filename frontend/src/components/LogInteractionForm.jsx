import React from "react";
import axios from "axios";

function LogInteractionForm({ formData, setFormData }) {

  const handleSave = async () => {
    try {
      await axios.post("http://127.0.0.1:8000/log-interaction", formData);
      alert("Saved successfully!");
    } catch (err) {
      console.error(err);
      alert("Error saving data");
    }
  };

  const inputStyle = {
    width: "100%",
    padding: "10px",
    marginBottom: "12px",
    borderRadius: "6px",
    border: "1px solid #ccc"
  };

  return (
    <div>
      <h2 style={{ marginBottom: "15px" }}>Log Interaction</h2>

      <input
        style={inputStyle}
        placeholder="Doctor Name"
        value={formData.doctor_name}
        onChange={(e) =>
          setFormData({ ...formData, doctor_name: e.target.value })
        }
      />

      <input
        style={inputStyle}
        placeholder="Interaction Type"
        value={formData.interaction_type}
        onChange={(e) =>
          setFormData({ ...formData, interaction_type: e.target.value })
        }
      />

      <input
        style={inputStyle}
        placeholder="Date"
        value={formData.date}
        onChange={(e) =>
          setFormData({ ...formData, date: e.target.value })
        }
      />

      <textarea
        style={{ ...inputStyle, height: "80px" }}
        placeholder="Notes"
        value={formData.notes}
        onChange={(e) =>
          setFormData({ ...formData, notes: e.target.value })
        }
      />

      <input
        style={inputStyle}
        placeholder="Sentiment"
        value={formData.sentiment}
        onChange={(e) =>
          setFormData({ ...formData, sentiment: e.target.value })
        }
      />

      <input
        style={inputStyle}
        placeholder="Follow Up"
        value={formData.follow_up}
        onChange={(e) =>
          setFormData({ ...formData, follow_up: e.target.value })
        }
      />

      <button
        onClick={handleSave}
        style={{
          width: "100%",
          padding: "12px",
          backgroundColor: "#28a745",
          color: "white",
          border: "none",
          borderRadius: "6px",
          fontWeight: "bold",
          cursor: "pointer"
        }}
      >
        Save Interaction
      </button>
    </div>
  );
}

export default LogInteractionForm;