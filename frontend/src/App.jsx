import Game from "./components/Game";
import Stats from "./components/Stats";

export default function App() {
  return (
    <div className="min-h-screen bg-gray-100 flex flex-col items-center justify-center">
      <Game />
      <Stats />
    </div>
  );
}