'use client'

import { useState } from "react";

export default function FloorPage() {

  const floors = [
    {id: 0, floor: 1},
    {id: 1, floor: 2},
    {id: 2, floor: 3},
    {id: 3, floor: 4}
  ]

  const [selectedFloorId, setSelectedFloorId] = useState(0);

  return (
    <main className="mx-auto max-w-4xl p-8">
      <h1 className="mb-4 text-3xl font-bold">
        Floor
      </h1>

      <div>
        <select
          value={floors[selectedFloorId].id}
          onChange={(e) => setSelectedFloorId(Number(e.target.value))}
          className="select"
          >
          {floors.map((option, index) => (
            <option key={index} value={option.id}>
              {option.floor}
            </option>
          ))}
        </select>
      </div>
    </main>
  );
}