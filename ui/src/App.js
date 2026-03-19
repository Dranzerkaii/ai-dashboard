import React, { useState } from "react";
import { Box, Typography, TextField, Button, CircularProgress } from "@mui/material";
import ChartDisplay from "./components/ChartDisplay";
import axios from "axios";

function App() {
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [chartData, setChartData] = useState(null);
  const [chartType, setChartType] = useState(null);
  const [error, setError] = useState(null);

  const handleSubmit = async () => {
    if (!question) return;
    setLoading(true);
    setError(null);

    try {
      const response = await axios.post("http://127.0.0.1:8000/api/query", { question });
      console.log("response.data", response.data)
      const data = response?.data

      if (data?.chart_type === "CANNOT_ANSWER") {
        setError("Please ask relevant questions!");
        setChartData(null);
      } else if(data?.status == "error"){
        setError(data?.message);
        setChartData(null);
      } else {
        setChartType(data?.chart_type);
        setChartData(data?.data);
      }
    } catch (err) {
      setError("Something went wrong! Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <Box display="flex" flexDirection="column" height="100vh">
      {/* Header */}
      <Box
        sx={{
          backgroundColor: "#43B02A", 
          color: "white",
          p: 2,
          flexShrink: 0
        }}
      >
        <Typography variant="h5">
          Conversational AI for Instant Business Intelligence Dashboards
        </Typography>
      </Box>

      {/* Body */}
      <Box sx={{ flex: 1, overflow: "auto", p: 2 }}>
        {loading && (
          <Box display="flex" justifyContent="center" mt={4}>
            <CircularProgress />
          </Box>
        )}
        {error && <Typography color="error">{error}</Typography>}
        {!loading && chartData && (
          <ChartDisplay chartType={chartType} data={chartData} />
        )}
      </Box>

      {/* Input Bar */}
      <Box
        sx={{
          flexShrink: 0,
          p: 2,
          display: "flex",
          gap: 1,
          borderTop: "1px solid #2b1b1b"
        }}
      >
        <TextField
          fullWidth
          placeholder="Ask a question..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSubmit()}
        />
        <Button 
          variant="contained" 
          onClick={handleSubmit}
          sx={{ backgroundColor: "#43B02A" }} 
        >
          Ask
        </Button>
      </Box>
    </Box>
  );
}

export default App;
