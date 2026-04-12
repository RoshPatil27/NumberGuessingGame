import { useDispatch, useSelector } from "react-redux";
import { startGame, sendGuess } from "../features/gameSlice";
import { useState } from "react";

export default function Game() {
  const dispatch = useDispatch();
  const { message, hint, result } = useSelector((s) => s.game);

  const [guess, setGuess] = useState("");

  return (
    <div className="bg-white p-6 rounded-2xl shadow-xl w-96">
      <h2 className="text-xl font-bold mb-4">🎯 Number Guessing AI Game</h2>

      <button
        onClick={() => dispatch(startGame())}
        className="bg-green-500 text-white px-4 py-2 rounded mb-4"
      >
        Start Game
      </button>

      <p className="text-gray-600">{message}</p>

      <input
        value={guess}
        onChange={(e) => setGuess(e.target.value)}
        className="w-full border p-2 mt-3"
        placeholder="Enter guess"
      />

      <button
        onClick={() => dispatch(sendGuess(Number(guess)))}
        className="bg-blue-500 text-white px-4 py-2 mt-3 rounded"
      >
        Guess
      </button>

      {hint && <p className="mt-3 text-purple-600">💡 {hint}</p>}
      {result === "correct" && (
        <p className="text-green-600 mt-3">🎉 Correct!</p>
      )}
    </div>
  );
}