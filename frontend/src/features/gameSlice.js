import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";
import axios from "axios";

const API = "http://127.0.0.1:5000";

export const startGame = createAsyncThunk("game/start", async () => {
  const res = await axios.get(`${API}/start`);
  return res.data;
});

export const sendGuess = createAsyncThunk("game/guess", async (guess) => {
  const res = await axios.post(`${API}/guess`, { guess }, {
    headers: { "Content-Type": "application/json" }
  });
  return res.data;
});

const slice = createSlice({
  name: "game",
  initialState: {
    message: "",
    result: null,
    hint: "",
    attempts: 0,
  },
  extraReducers: (builder) => {
    builder
      .addCase(startGame.fulfilled, (state, action) => {
        state.message = action.payload.message;
      })
      .addCase(sendGuess.fulfilled, (state, action) => {
        state.result = action.payload.result;
        state.hint = action.payload.hint || "";
        state.attempts = action.payload.attempts || state.attempts;
      });
  },
});

export default slice.reducer;