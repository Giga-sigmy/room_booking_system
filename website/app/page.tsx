"use client"

import { useEffect } from "react";
import { useRouter } from "next/navigation";

const features = [
	{
		header: "Simple Room Selection",
		text: "Clean, intuitive room picking through a floor layout and room list, making it easy to find the right space in seconds. Choose the right room with confidence using a clear visual overview and quick filters that reduce the search time to a few clicks.",
	},
	{
		header: "Detailed Room View",
		text: "Each room includes a clear overview with availability status, room appearance, and a simple visual indication of free versus booked spaces. See room details at a glance, understand capacity and status instantly, and make smarter booking decisions without confusion.",
	},
	{
		header: "Multi-Room Booking Management",
		text: "Book multiple rooms across different days and time slots while administrators manage conflicts and resolve room scheduling issues efficiently. Coordinate reservations across many spaces and time slots with a transparent process that helps administrators resolve conflicts before they become a problem.",
	},
];

export default function Home() {
  const ip: string = process.env.NEXT_PUBLIC_API_IP ?? "";
  const router = useRouter();

  const handleFloorButtonClick = () => {
    router.push("/floor");
  };

  const handleRoomsButtonClick = () => {
    router.push("/rooms");
  };

  const pingApi = () => {
    if (!ip) return;

    fetch(`${ip}/health`)
      .then((response) => {
        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
      })
      .then((data: { status: string }) => {
        const result = { status: data.status };
        if (result.status !== "ok") {
          throw new Error(`HTTP error! status: ${result.status}`);
        }
      })
      .catch((error) => console.error("Error:", error));
  };

  useEffect(() => {
    pingApi();
  }, []);

  return (
    <main>
      <h1>
        Room booking system is application for booking rooms.
        You can book room from rooms list or easly pick from the floor layout.
      </h1>

      <div className="content-row">
        <div className="row">
          <button type="button" onClick={handleRoomsButtonClick}>
            Click to see rooms list
          </button>
          <button type="button" onClick={handleFloorButtonClick}>
            Click to see floor layout
          </button>
        </div>
      </div>

      <div className="content-row">
        <p>
          Discover your possibilities
        </p>
        <div className="feature-grid">
          {features.map((feature) => (
            <div key={feature.header} className="content">
              <div className="content-header">{feature.header}</div>
              <p>{feature.text}</p>
            </div>
          ))}
        </div>
      </div>
    </main>
  );
}
