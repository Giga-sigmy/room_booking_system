"use client"

import { useRouter } from "next/navigation";
import { useState } from "react";
import Navigation from "./Navigation";

export default function Header() {
  const [username, setUsername] = useState<String>("")
  const [islLogged, setIsLogged] = useState<boolean>(false)
  const router = useRouter();

  const handleTitleClick = () => {
    router.push("/");
  }

  const handleLoginButtonClick = () => {
    router.push("/login");
  }

  return (
    <div className="header">
      <Navigation />
      <h1 onClick={handleTitleClick}>
        Room Booking Service
      </h1>
      {islLogged ? (
        <div>
          Hello {username}
        </div>
      ) : (
        <button onClick={handleLoginButtonClick}>
          Login
        </button>
      )}
    </div>
  );
}
