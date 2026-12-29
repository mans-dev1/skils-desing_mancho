import React from "react"
import { createRoot } from "react-dom/client"
import Departures from "./dashboard/Departures"
import Tea from "./mobile/Tea"

const root = document.getElementById("studio")!
const searchParams = new URLSearchParams(location.search)
createRoot(root).render(root.dataset.example === "dashboard" ?
  <Departures filter={searchParams.get("filter") ?? ""} failed={searchParams.has("error")} /> :
  <Tea failed={searchParams.has("error")} />)
