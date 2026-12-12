"use client"

import { useRouter } from "next/navigation";
import { useState } from "react";

export default function Navigation() {
  const router = useRouter();

  const handleClickIndex = () => {
    router.push("/");
  }

  const handleClickFloor = () => {
    router.push("/floor");
  }

  const handleClickRooms = () => {
    router.push("/rooms");
  }

  const handleClickProfile = () => {
    router.push("/profile");
  }

  return (
    <div className="navigation">
      <div>
        Navigate
      </div>
      <div className="nav-list">
        <a onClick={handleClickIndex}>
          Main page
        </a>
        <a onClick={handleClickFloor}>
          Floors
        </a>
        <a onClick={handleClickRooms}>
          List of rooms
        </a>
        <a onClick={handleClickProfile}>
          Profile
        </a>
      </div>
    </div>
  );
}
