import { HashRouter as Router, Routes, Route } from "react-router-dom"
import { Dashboard } from "./Pages/dashboard"
import { Home } from "./Pages/home"
import { Inventory } from "./Pages/inventory"

function App() {
	return(
		<Router>
			<Routes>
				<Route path="/" element={<Home/>}/>
				<Route path="/Dashboard" element={<Dashboard/>}/>
				<Route path="/Inventory" element={<Inventory/>}/>
			</Routes>
		</Router>
	)
}

export default App
