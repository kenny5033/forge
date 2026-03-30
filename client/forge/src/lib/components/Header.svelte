<script lang="ts">
	import { faBars } from "@fortawesome/free-solid-svg-icons";
	import { FontAwesomeIcon } from "@fortawesome/svelte-fontawesome";

</script>

<header>
	<div>
		<h1>FORGE</h1>
		<h2>Workout app</h2>
	</div>
	<nav>
			<FontAwesomeIcon icon={faBars} size={"2x"} />
	</nav>
</header>

<style>
header {
	display: flex;
	align-items: center;
	gap: 2em;

	div {
		display: flex;
		flex-direction: column;

		h1 {
			color: var(--forge-orange);
			margin: 0;
			font-size: 32pt;
		}

		h2 {
			margin: 0;
			font-size: 16pt;
		}
	}

	nav {
		margin-left: auto;
	}
}
</style>
