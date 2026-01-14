"use client";
import Image from "next/image";
import { useState } from "react";

export default function Home() {
    const [users, setUsers] = useState([]);

    async function getApi(){
        const response = await fetch("http://localhost:8000/api/hello");
        const data = await response.json();
        if(data){
            setUsers(data);
            return users;
        }
        else{
            return "none right now!";
        }

    }

    async function handleOnClick(){
        await getApi();
    }

  return (
    <div className="flex min-h-screen items-center justify-center bg-zinc-50 font-sans dark:bg-black">
      <main className="flex min-h-screen w-full max-w-3xl flex-col items-center justify-between py-32 px-16 bg-white dark:bg-black sm:items-start">
          <button onClick={getApi}>CLICK HERE</button>
        <p className="text-white text-xl">{apiResult}</p>
      </main>
    </div>
  );
}
