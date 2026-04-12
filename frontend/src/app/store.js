import { configureStore } from "@reduxjs/toolkit";
import gameReducer from "../features/gameSlice"; // adjust path if needed

export const store = configureStore({
  reducer: {
    game: gameReducer,
  },
});